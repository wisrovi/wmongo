"""02_read_by_nested_path.py - Single Responsibility: READ BY NESTED PATH

Queries N-level nested documents using MongoDB dotted notation filter.
Matches nested Level 4 field: department.manager.contact.address.city.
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


def read_by_nested_path():
    """Query documents using MongoDB nested dotted key notation."""
    print("=== Step 2: READ BY NESTED PATH (Dotted Notation Query) ===")

    with WMongo(database="mydb", verbose=False, **CREDENTIALS) as wm:
        # Match Level 4 nested field in MongoDB
        query = {"department.manager.contact.address.city": "San Francisco"}
        results = wm.find("companies", query)

        print(f"Query {{'department.manager.contact.address.city': 'San Francisco'}}: Found {len(results)} document(s)")

        for doc in results:
            print(f"  - Document _id : {doc.get('_id')}")
            print(f"  - Company Name : '{doc.get('company_name')}'")
            print(f"  - Dept Name    : {doc['department']['name']}")
            print(f"  - City         : {doc['department']['manager']['contact']['address']['city']}")
            print(f"  - Geo Lat      : {doc['department']['manager']['contact']['address']['geo']['lat']}")


if __name__ == "__main__":
    read_by_nested_path()
