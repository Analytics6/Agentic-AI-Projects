from .policy_retrieval import _sync_policy_index
from .chroma import get_collection
from ..database import initialize_database


def main() -> None:
    initialize_database()
    _sync_policy_index()
    print(f"Policy index is ready with {get_collection().count()} chunks.")


if __name__ == "__main__":
    main()
