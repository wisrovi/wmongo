# WMongo N-Level Nested Document CRUD Example

This example demonstrates how **WMongo** supports $N$-level nested document storage, dotted-path querying, and deep field updates in MongoDB.

## Key Technologies & Libraries

- **Python 3.10+**: Core programming language.
- **Pydantic v2**: Nested schema validation and model serialization.
- **PyMongo**: MongoDB driver.
- **WMongo**: Wrapper for MongoDB operations with caching and notification support.

## Directory & File Structure

```text
examples/wmongo_nested_crud/
├── dto/
│   ├── __init__.py
│   └── company.py                    # Pydantic DTO models (GeoCoordinates -> Address -> ContactInfo -> Manager -> Department -> Company)
├── 01_create.py                      # Single Responsibility: CREATE (Insert 5-level nested document)
├── 02_read_by_nested_path.py         # Single Responsibility: READ (Dotted notation query matching Level 4 city)
├── 03_update_nested_fields.py        # Single Responsibility: UPDATE (Update deep nested fields via dotted key notation)
└── 04_delete_by_nested_query.py      # Single Responsibility: DELETE (Delete documents by nested query)
```

## Running the Example Steps

Execute each CRUD step independently in sequence:

```bash
python 01_create.py
python 02_read_by_nested_path.py
python 03_update_nested_fields.py
python 04_delete_by_nested_query.py
```
