from typing import Any, TypedDict

from dotenv import load_dotenv
from langgraph.graph import END, START, StateGraph

from .agents import (
    intent_agent,
    loyalty_agent,
    order_agent,
    policy_agent,
    product_agent,
    response_agent,
    returns_agent,
)
from .agents.common import AgentResult

load_dotenv()

AGENT_LABELS = {
    "intent_agent": "Intent router",
    "order_agent": "Order specialist",
    "product_agent": "Product specialist",
    "returns_agent": "Returns specialist",
    "loyalty_agent": "Loyalty specialist",
    "policy_agent": "Store policy specialist",
    "response_agent": "Response writer",
}

AGENT_RUNNERS = {
    "order": order_agent.run,
    "product": product_agent.run,
    "returns": returns_agent.run,
    "loyalty": loyalty_agent.run,
    "policy": policy_agent.run,
}


class SupportState(TypedDict):
    customer_id: int
    question: str
    intent: str
    context: str
    system_prompt: str
    sources: list[dict[str, Any]]
    answer: str
    llm_mode: str


def _intent_node(state: SupportState) -> dict[str, str]:
    return {"intent": intent_agent.run(state["question"])}


def _specialist_node(agent_name: str):
    def run(state: SupportState) -> dict[str, Any]:
        result: AgentResult = AGENT_RUNNERS[agent_name](
            state["question"],
            state["customer_id"],
        )
        return {
            "context": result.context,
            "system_prompt": result.system_prompt,
            "sources": result.sources,
        }

    return run


def _response_node(state: SupportState) -> dict[str, str]:
    return response_agent.run(
        state["question"],
        state["context"],
        state["system_prompt"],
    )


workflow = StateGraph(SupportState)
workflow.add_node("intent_agent", _intent_node)
for agent_name in AGENT_RUNNERS:
    workflow.add_node(f"{agent_name}_agent", _specialist_node(agent_name))
workflow.add_node("response_agent", _response_node)
workflow.add_edge(START, "intent_agent")
workflow.add_conditional_edges(
    "intent_agent",
    lambda state: f"{state['intent']}_agent",
    {f"{agent_name}_agent": f"{agent_name}_agent" for agent_name in AGENT_RUNNERS},
)
for agent_name in AGENT_RUNNERS:
    workflow.add_edge(f"{agent_name}_agent", "response_agent")
workflow.add_edge("response_agent", END)
support_graph = workflow.compile()


def _initial_state(customer_id: int, question: str) -> SupportState:
    return {
        "customer_id": customer_id,
        "question": question,
        "intent": "",
        "context": "",
        "system_prompt": "",
        "sources": [],
        "answer": "",
        "llm_mode": "",
    }


def answer_question(customer_id: int, question: str) -> dict[str, Any]:
    result = support_graph.invoke(_initial_state(customer_id, question))
    return {
        "answer": result["answer"],
        "intent": result["intent"],
        "llm_mode": result["llm_mode"],
        "sources": result["sources"],
    }


def answer_policy_question(question: str) -> dict[str, Any]:
    result: AgentResult = policy_agent.run(question, 0)
    response = response_agent.run(question, result.context, result.system_prompt)
    return {
        "answer": response["answer"],
        "context": result.context,
        "sources": result.sources,
        "llm_mode": response["llm_mode"],
    }


def stream_question(customer_id: int, question: str):
    state = _initial_state(customer_id, question)
    for update in support_graph.stream(state, stream_mode="updates"):
        for node_name, values in update.items():
            state.update(values)
            yield {
                "type": "progress",
                "agent": node_name,
                "label": AGENT_LABELS[node_name],
                "status": "completed",
                "intent": state["intent"],
            }
    yield {
        "type": "answer",
        "answer": state["answer"],
        "intent": state["intent"],
        "llm_mode": state["llm_mode"],
        "sources": state["sources"],
    }
