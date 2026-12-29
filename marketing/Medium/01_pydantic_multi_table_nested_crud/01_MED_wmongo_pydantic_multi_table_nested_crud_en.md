# 5-Level Nested Pydantic CRUD & Multi-Table Registry in wmongo v1.1.0
## Architectural Deep Dive: Managing multiple MongoDB collections with raw PyMongo dictionaries leads to scattered collection names and untyped nested payloads. wmongo v1.1.0 introduces a multi-table repository registry (`app[Model]`, `app['name']`, `app.name`) and validates 5-level nested Pydantic schemas.

*By William Steve Rodriguez Villamizar (Wisrovi) · https://orcid.org/0009-0005-0710-1861 · Wisrovi Suite*

### 1. The Technical Dilemma
Applications rarely use a single MongoDB collection. Teams end up passing raw collection strings across services while nested documents (Company -> Department -> Manager -> ContactInfo -> Address -> GeoCoordinates) lack typed validation before hitting MongoDB.

Why keep `WMongo` compatible with both single-model (`WMongo(model=User)`) and multi-table (`WMongo(models=[...])`) modes? Existing callers keep zero-breakage legacy behavior while new services gain centralized model-to-collection routing and context-manager cleanup (`with WMongo(...) as wm:`).

![5-Level Nested Pydantic Schema & Multi-Table Registry (wmongo v1.1.0)](https://raw.githubusercontent.com/wisrovi/wmongo/main/marketing/assets/charts/01_pydantic_multi_table_nested_crud.png)

### 2. Internal Implementation & Verification
In `wmongo/wmongo/controller.py` (479 LOC), `WMongo(models=[...])` registers each Pydantic `BaseModel` via `register_model()` into `_repositories` and `_repositories_by_name`, enabling three uniform access patterns: `app[Model]`, `app['model']`, and `app.model`. The `examples/wmongo_nested_crud/` suite demonstrates 5-level nested CRUD across 6 Pydantic classes and 17 typed fields, backed by 5 unit tests in `tests/` (`test_multi_table.py` and `test_ghost_audit.py`).

```python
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
```

![WMongo Sync vs WMongoAsync (Motor) & Redis Pub/Sub Architecture](https://raw.githubusercontent.com/wisrovi/wmongo/main/marketing/assets/charts/02_async_motor_redis_notifications.png)

### 3. Key Engineering Highlights (Verified Repo Facts)
1. **Multi-table registry in WMongo(models=[...]) with app[Model], app['name'], and app.name accessors**
2. **5-level nested Pydantic example (Company -> Department -> Manager -> ContactInfo -> Address -> GeoCoordinates, 17 fields)**
3. **4 example suites (14 Python scripts) + 5 pytest unit tests in tests/ (test_multi_table.py, test_ghost_audit.py)**

> **Open Technical Question:** How do you organize multi-collection Pydantic models in MongoDB services—centralized registries or per-collection DAO classes?

---
*Install: `pip install wmongo` · Explore [wisrovi/wmongo](https://github.com/wisrovi/wmongo) · PyPI: [wmongo](https://pypi.org/project/wmongo/) · Wisrovi Suite: [wisrovi.dev](https://wisrovi.dev)*
