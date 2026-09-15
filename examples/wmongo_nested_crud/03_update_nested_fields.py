"""03_update_nested_fields.py - Single Responsibility: UPDATE NESTED FIELDS

Updates deep N-level nested fields using MongoDB $set operator with dotted key notation.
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


def update_nested_fields():
    """Update deep nested document fields via dotted notation."""
    print("=== Step 3: UPDATE NESTED FIELDS (Deep Field Updates) ===")

    with WMongo(database="mydb", verbose=False, **CREDENTIALS) as wm:
        match_query = {"company_name": "TechCorp Global"}
        update_payload = {
            "department.budget": 8500000.00,
            "department.manager.contact.address.city": "Austin",
            "department.manager.contact.address.geo.lat": 30.2672,
            "department.manager.contact.address.geo.lon": -97.7431,
        }

        updated_count = wm.update("companies", match_query, update_payload)
        print(f"Updated {updated_count} document(s) successfully.")

        # Verify updated fields by querying new city
        updated_docs = wm.find("companies", {"department.manager.contact.address.city": "Austin"})
        print(f"\nVerification query matching updated city 'Austin': Found {len(updated_docs)} document(s)")
        for doc in updated_docs:
            print(f"  - New Dept Budget : ${doc['department']['budget']:,.2f}")
            print(f"  - New City        : {doc['department']['manager']['contact']['address']['city']}")
            print(f"  - New Lat/Lon     : {doc['department']['manager']['contact']['address']['geo']['lat']}, {doc['department']['manager']['contact']['address']['geo']['lon']}")


if __name__ == "__main__":
    update_nested_fields()
