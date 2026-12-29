# Redis ex=300s Cache Keys & 5-Level Nested Pydantic DTOs in wmongo v1.1.0
## Architectural Deep Dive: Deeply nested MongoDB documents and repeated `find()` queries need both strict schema validation and predictable cache keys. wmongo v1.1.0 pairs `ex=300`s Redis key patterns (`cache:{collection}:{id}` and `cache:{collection}:{query}`) with a 5-level nested Pydantic DTO (`Company` -> `GeoCoordinates`, 17 fields).

*By William Steve Rodriguez Villamizar (Wisrovi) · https://orcid.org/0009-0005-0710-1861 · Wisrovi Suite*

### 1. The Technical Dilemma
Nested documents (`Company -> Department -> Manager -> ContactInfo -> Address -> GeoCoordinates`) easily drift into untyped dicts, while ad-hoc Redis caching creates inconsistent key formats and stale entries without explicit TTLs.

Using deterministic `cache:{collection}:{id}` and `cache:{collection}:{query}` keys with `ex=300` keeps Redis caching opt-in and transparent (`use_cache=True` only when `redis_host`, `redis_port`, `redis_db` pass `ping()`), while `model_dump()` hands MongoDB clean validated dictionaries.

![Redis ex=300s Cache Keys & 5-Level Nested Pydantic DTO (17 Fields)](https://raw.githubusercontent.com/wisrovi/wmongo/main/marketing/assets/charts/05_redis_ttl_cache_5level_nested_dto.png)

### 2. Internal Implementation & Verification
Both `WMongo` and `WMongoAsync` serialize payloads with `json.dumps()` and store them in Redis with `ex=300` (300s TTL) under `cache:{collection}:{inserted_id}` on `insert()` and `cache:{collection}:{str(query)}` on `find()`. Meanwhile, `examples/wmongo_nested_crud/dto/company.py` models 6 Pydantic classes across 5 nested levels (17 typed fields total), exercised across 4 CRUD scripts (`01_create.py` to `04_delete_by_nested_query.py`) using dot-notation queries like `department.manager.contact.address.geo.lat`.

```python
from examples.wmongo_nested_crud.dto import (
    Address, Company, ContactInfo, Department, GeoCoordinates, Manager
)
from wmongo import WMongo

company = Company(
    company_name="TechCorp", department=Department(
        name="AI", budget=5e6, manager=Manager(
            name="Dr. Connor", title="VP", contact=ContactInfo(
                email="ai@techcorp.com", phone="+1-555-0199",
                address=Address(street="100 Way", city="SF", country="USA",
                                geo=GeoCoordinates(lat=37.7749, lon=-122.4194))))))
with WMongo(database="mydb", redis_host="localhost", redis_port=6379, redis_db=0) as wm:
    wm.insert("companies", company.model_dump())  # cache:companies:<id> ex=300
    hits = wm.find("companies", {"department.manager.contact.address.city": "SF"})
```

![WMongo Sync vs WMongoAsync (Motor) & Redis Pub/Sub Architecture](https://raw.githubusercontent.com/wisrovi/wmongo/main/marketing/assets/charts/02_async_motor_redis_notifications.png)

### 3. Key Engineering Highlights (Verified Repo Facts)
1. **Deterministic Redis keys with ex=300s TTL: cache:{collection}:{id} on insert() and cache:{collection}:{query} on find()**
2. **5-level nested Pydantic DTO (Company->Department->Manager->ContactInfo->Address->GeoCoordinates, 17 fields)**
3. **4 end-to-end scripts in examples/wmongo_nested_crud/ supporting MongoDB dot-notation path queries**

> **Open Technical Question:** How do you key your Redis read-through cache for nested MongoDB queries—by serialized filter string or hashed query signatures?

---
*Install: `pip install wmongo` · Explore [wisrovi/wmongo](https://github.com/wisrovi/wmongo) · PyPI: [wmongo](https://pypi.org/project/wmongo/) · Wisrovi Suite: [wisrovi.dev](https://wisrovi.dev)*
