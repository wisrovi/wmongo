"""04_delete_by_nested_query.py - Single Responsibility: DELETE BY NESTED QUERY

Deletes nested documents matching query criteria.
"""

try:
    from .dto import Company
except ImportError:
    from dto import Company
from wmongo import WMongo

CREDENTIALS = {
    "uri": "mongodb://localhost:27017",
    "username": "root",
    "password": "example",
}


def delete_by_nested_query():
    """Delete documents matching nested query criteria."""
    print("=== Step 4: DELETE BY NESTED QUERY ===")

    with WMongo(database="mydb", verbose=False, **CREDENTIALS) as wm:
        match_query = {"department.manager.contact.address.city": "Austin"}
        deleted_count = wm.delete("companies", match_query)
        print(f"Deleted {deleted_count} document(s) matching city 'Austin'.")

        remaining = wm.find("companies", {})
        print(f"Remaining documents in 'companies' collection: {len(remaining)}")


if __name__ == "__main__":
    delete_by_nested_query()
