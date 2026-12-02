from .common import AgentResult, load_prompt
from ..database import connect


def run(question: str, customer_id: int) -> AgentResult:
    del question, customer_id
    with connect() as connection:
        policies = connection.execute(
            "SELECT topic, details FROM support_policies WHERE topic IN ('returns', 'refunds')"
        ).fetchall()
    context = " ".join(
        f"{row['topic'].title()}: {row['details']}" for row in policies
    )
    return AgentResult("returns", context, load_prompt("returns"))
