# wmongo v1.1.0 — Bilingual Marketing Campaign Assets

This directory contains the automated, bilingual (English and Spanish) 6-platform marketing campaign for **wmongo v1.1.0** (`pip install wmongo`), part of the **Wisrovi Suite**. All metrics, class names, and architectural details are verified directly from the repository source code (`wmongo/controller.py`, `wmongo/jwt.py`, `pyproject.toml`, `examples/`, and `tests/`) with zero synthetic numbers.

## Campaign Structure

The generator script [`build_wmongo_marketing.py`](./build_wmongo_marketing.py) builds **5 architectural pillars** across **6 platforms** in both **EN** and **ES** (60 scheduled rows tracked in [`marketing_master_tracking.csv`](./marketing_master_tracking.csv)):

1. **Pillar 01 (`01_pydantic_multi_table_nested_crud`)**: Multi-table Pydantic registries (`WMongo(models=[...])`), 3 access modes (`app[Model]`, `app['name']`, `app.name`), and 5-level nested CRUD schemas.
2. **Pillar 02 (`02_async_motor_redis_notifications`)**: Synchronous `WMongo` (PyMongo) vs. asynchronous `WMongoAsync` (Motor), optional Redis caching (`ex=300s`), and `RedisQueueManager` Pub/Sub change notifications.
3. **Pillar 03 (`03_fernet_jwt_rbac_forensic_schema`)**: Fernet symmetric encryption, `TokenManager` (PyJWT HS256), collection-level RBAC (`has_permission()`), `read_only=True` write guards, and `ForensicModel` audit schema.
4. **Pillar 04 (`04_rbac_permissions_readonly_guards`)**: Collection-level RBAC (`has_permission(user_id, collection)` against `roles`), `read_only=True` `PermissionError` guards on `insert`/`update`/`delete`, and context manager `__enter__`/`__exit__` lifecycle cleanup.
5. **Pillar 05 (`05_redis_ttl_cache_5level_nested_dto`)**: Deterministic Redis `ex=300`s cache key patterns (`cache:{collection}:{id}` and `cache:{collection}:{query}`) paired with the 5-level nested Pydantic DTO (`Company->Department->Manager->ContactInfo->Address->GeoCoordinates`, 17 fields).

### Platform Outputs

| Directory | Format | Notes |
| --- | --- | --- |
| `LinkedIn/` | `.md` (EN/ES) + `companion_en.pdf` / `companion_es.pdf` | Zero URLs in post body; 7-page A6 (105x148 mm) PDF slide decks with inline SVG diagrams and clickable `/URI` links. |
| `Medium/` | `.md` (EN/ES) | 3-section architectural deep dives with embedded charts and Python snippets. |
| `Dev.to/` | `.md` (EN/ES) | Draft posts (`published: false` YAML frontmatter) with charts, trade-offs, and install commands. |
| `Reddit/` | `*_en.md` + `*_es_comment.md` | `[Showcase]` posts with verified highlights, install commands, and Spanish companion comment threads. |
| `X/` | `.md` (EN/ES) | 4-tweet threads (`1/4`–`4/4`) validated to stay within 280 weighted `t.co` characters per tweet. |
| `Indie_Hackers/` | `.md` (EN/ES) | Builder-focused architecture breakdowns with charts, snippets, and community questions. |

## Architecture Charts (`assets/charts/`)

All charts are rendered at dark-theme publication quality using `matplotlib`:

- `01_pydantic_multi_table_nested_crud.png` — 5-level nested Pydantic schema depth, field counts, and multi-table registry surface.
- `02_async_motor_redis_notifications.png` — `WMongo` vs. `WMongoAsync` (Motor) CRUD parity and Redis Pub/Sub notification pipeline.
- `03_fernet_jwt_rbac_forensic_schema.png` — Security surface (`ForensicModel` fields, `test_ghost_audit.py` unit tests, `TokenManager`, Fernet crypto, and `read_only` guards).
- `04_rbac_permissions_readonly_guard.png` — Collection RBAC (`has_permission()` against `roles`), `read_only=True` write guards (`insert`/`update`/`delete`), and `__enter__`/`__exit__` context manager cleanup.
- `05_redis_ttl_cache_5level_nested_dto.png` — Redis `ex=300`s cache key patterns (`cache:{collection}:{id}`, `cache:{collection}:{query}`) and 5-level nested Pydantic DTO (17 fields in `examples/wmongo_nested_crud/dto/company.py`).

## Key Technologies and Libraries

- **Python 3**: Core generator script (`build_wmongo_marketing.py`) using standard library modules (`csv`, `re`, `subprocess`, `tempfile`, `datetime`, `pathlib`).
- **Matplotlib & NumPy**: Programmatic generation of dark-theme architectural PNG charts (`assets/charts/*.png`).
- **Google Chrome (Headless)**: HTML-to-PDF rendering (`--headless --print-to-pdf`) for 7-page A6 LinkedIn companion decks (`105mm x 148mm`).
- **wmongo (`pymongo`, `motor`, `pydantic`, `cryptography`, `PyJWT`, `loguru`, `wredis`)**: Target Python MongoDB ODM/wrapper documented across all campaign assets.

## Regenerating Assets

```bash
python3 marketing/build_wmongo_marketing.py
```
