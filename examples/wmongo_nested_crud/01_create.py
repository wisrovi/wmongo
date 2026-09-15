"""01_create.py - Single Responsibility: CREATE (WMongo N-Level Document)

Inserts a 5-level nested Pydantic Company document into MongoDB collection 'companies'.
"""

try:
    from .dto import Address, Company, ContactInfo, Department, GeoCoordinates, Manager
except ImportError:
    from dto import Address, Company, ContactInfo, Department, GeoCoordinates, Manager
from wmongo import WMongo

CREDENTIALS = {
    "uri": "mongodb://localhost:27017",
    "username": "root",
    "password": "example",
}


def create_nested_company():
    """Create and insert a 5-level nested company document into MongoDB via WMongo."""
    print("=== Step 1: CREATE (Insert 5-Level Nested Company Document into MongoDB) ===")

    company = Company(
        company_name="TechCorp Global",
        department=Department(
            name="Artificial Intelligence",
            budget=5000000.00,
            manager=Manager(
                name="Dr. Sarah Connor",
                title="VP of AI Systems",
                contact=ContactInfo(
                    email="sarah.connor@techcorp.com",
                    phone="+1-555-0199",
                    address=Address(
                        street="100 Innovation Way",
                        city="San Francisco",
                        country="USA",
                        geo=GeoCoordinates(lat=37.7749, lon=-122.4194),
                    ),
                ),
            ),
        ),
    )

    with WMongo(database="mydb", verbose=False, **CREDENTIALS) as wm:
        doc_id = wm.insert("companies", company.model_dump())
        print(f"Successfully inserted record into MongoDB 'companies' collection:")
        print(f"  - Inserted _id                       : {doc_id}")
        print(f"  - Company Name                       : '{company.company_name}'")
        print(f"  - Dept (Level 2)                     : {company.department.name}")
        print(f"  - Manager (Level 3)                  : {company.department.manager.name}")
        print(f"  - City (Level 4)                     : {company.department.manager.contact.address.city}")
        print(f"  - Geo Lat (Level 5)                  : {company.department.manager.contact.address.geo.lat}")


if __name__ == "__main__":
    create_nested_company()
