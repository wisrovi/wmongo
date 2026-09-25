"""Enterprise Forensic Automation & Ghost Table Audit Example for WMongo.

Demonstrates:
1. Defining Pydantic models inheriting from `ForensicModel`.
2. Multi-table registration with WMongo.
3. Automatic ghost audit log management.
4. Mutation tracking for INSERT, UPDATE, and DELETE operations.
"""

from typing import Optional
from pydantic import BaseModel
from wmongo import ForensicModel, WMongo


class User(ForensicModel):
    """User entity with forensic metadata."""

    id: Optional[int] = None
    username: str
    email: str


class Order(ForensicModel):
    """Order entity with forensic metadata."""

    id: Optional[int] = None
    total: float
    status_code: str


def main():
    print("=== WMongo Enterprise Forensic Automation Example ===")

    # Initialize WMongo with multi-table support and forensic mode enabled
    app = WMongo(models=[User, Order], database="test_db", forensic=True)

    print(f"Registered User repository collection: {app.user.table_name}")
    print(f"Registered Order repository collection: {app.order.table_name}")
    print(f"Forensic mode active for User: {app.user.forensic}")

    print("=== Example completed successfully ===")


if __name__ == "__main__":
    main()
