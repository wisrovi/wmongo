Managing multiple MongoDB collections with raw PyMongo dictionaries leads to scattered collection names and untyped nested payloads. wmongo v1.1.0 introduces a multi-table repository registry (`app[Model]`, `app['name']`, `app.name`) and validates 5-level nested Pydantic schemas.

In `wmongo/wmongo/controller.py` (479 LOC), `WMongo(models=[...])` registers each Pydantic `BaseModel` via `register_model()` into `_repositories` and `_repositories_by_name`, enabling three uniform access patterns: `app[Model]`, `app['model']`, and `app.model`. The `examples/wmongo_nested_crud/` suite demonstrates 5-level nested CRUD across 6 Pydantic classes and 17 typed fields, backed by 5 unit tests in `tests/` (`test_multi_table.py` and `test_ghost_audit.py`).

Why keep `WMongo` compatible with both single-model (`WMongo(model=User)`) and multi-table (`WMongo(models=[...])`) modes? Existing callers keep zero-breakage legacy behavior while new services gain centralized model-to-collection routing and context-manager cleanup (`with WMongo(...) as wm:`).

▸ Multi-table registry in WMongo(models=[...]) with app[Model], app['name'], and app.name accessors
▸ 5-level nested Pydantic example (Company -> Department -> Manager -> ContactInfo -> Address -> GeoCoordinates, 17 fields)
▸ 4 example suites (14 Python scripts) + 5 pytest unit tests in tests/ (test_multi_table.py, test_ghost_audit.py)

Install: pip install wmongo

Try & verify in 10 seconds:
from pydantic import BaseModel
from wmongo import WMongo

class User(BaseModel):
    name: str
    email: str

class Product(BaseModel):
    title: str
    price: float

app = WMongo(models=[User, Product], database="mydb")
assert app[User].table_name == "user"
assert app["product"].table_name == "product"
assert app.user.table_name == "user"

Swipe through the attached 7-slide A6 engineering guide (companion_en.pdf) for the architecture diagram, both verified charts, and full Wisrovi Suite references.

❓ How do you organize multi-collection Pydantic models in MongoDB services—centralized registries or per-collection DAO classes?

Author: William Steve Rodriguez Villamizar (Wisrovi)
🔗 GitHub repo, PyPI package, Wisrovi Suite portal & ORCID in the first comment and Slide 7 of the attached PDF.

#Python #MongoDB #Pydantic #OpenSource #WisroviSuite
