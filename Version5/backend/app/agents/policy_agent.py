from .common import AgentResult, load_prompt
from ..rag.policy_retrieval import retrieve_policies


def run(question: str, customer_id: int) -> AgentResult:
    del customer_id
    documents = retrieve_policies(question)
    context = "\n".join(
        f"{document['title']}: {document['content']}" for document in documents
    )
    if not context:
        context = (
            "No matching policy passage was found. Ask the customer to clarify their "
            "policy question or contact store support."
        )
    return AgentResult("policy", context, load_prompt("policy"), documents)
