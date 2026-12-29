---
title: "CRUD Pydantic Anidado en 5 Niveles y Registro Multi-Tabla en wmongo v1.1.0"
published: false
tags: python, mongodb, opensource, spanish
---

# CRUD Pydantic Anidado en 5 Niveles y Registro Multi-Tabla en wmongo v1.1.0

Gestionar múltiples colecciones MongoDB con diccionarios PyMongo crudos dispersa nombres de colección y rompe esquemas anidados. wmongo v1.1.0 aporta un registro multi-tabla (`app[Model]`, `app['name']`, `app.name`) y valida modelos Pydantic anidados en 5 niveles.

*Por William Steve Rodriguez Villamizar (Wisrovi) · https://orcid.org/0009-0005-0710-1861 · Suite Wisrovi*

![Esquema Pydantic Anidado en 5 Niveles y Registro Multi-Tabla (wmongo v1.1.0)](https://raw.githubusercontent.com/wisrovi/wmongo/main/marketing/assets/charts/01_pydantic_multi_table_nested_crud.png)

## Arquitectura y Compromiso de Diseño
En `wmongo/wmongo/controller.py` (479 LOC), `WMongo(models=[...])` registra cada `BaseModel` de Pydantic mediante `register_model()` en `_repositories` y `_repositories_by_name`, habilitando tres accesos uniformes: `app[Model]`, `app['model']` y `app.model`. La suite `examples/wmongo_nested_crud/` demuestra CRUD anidado en 5 niveles con 6 clases Pydantic y 17 campos tipados, respaldado por 5 tests unitarios en `tests/` (`test_multi_table.py` y `test_ghost_audit.py`).

¿Por qué mantener `WMongo` compatible con modo mono-modelo (`WMongo(model=User)`) y multi-tabla (`WMongo(models=[...])`)? El código legado conserva compatibilidad total mientras los nuevos servicios ganan enrutamiento centralizado y cierre automático con context manager (`with WMongo(...) as wm:`).

![WMongo Sync vs WMongoAsync (Motor) y Arquitectura Redis Pub/Sub](https://raw.githubusercontent.com/wisrovi/wmongo/main/marketing/assets/charts/02_async_motor_redis_notifications.png)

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

## Por qué esta arquitectura marca la diferencia
- **Registro multi-tabla en WMongo(models=[...]) con accesos app[Model], app['name'] y app.name**
- **Ejemplo Pydantic en 5 niveles (Company -> Department -> Manager -> ContactInfo -> Address -> GeoCoordinates, 17 campos)**
- **4 suites de ejemplos (14 scripts Python) + 5 tests pytest en tests/ (test_multi_table.py, test_ghost_audit.py)**
- **Inicialización compatible mono-modelo y multi-tabla en wmongo v1.1.0 (pyproject.toml)**

**Instalación:** `pip install wmongo`

**Pregunta para la comunidad:** ¿Cómo organizáis modelos Pydantic multi-colección en MongoDB: registros centralizados o clases DAO por colección?

- GitHub: https://github.com/wisrovi/wmongo
- PyPI: https://pypi.org/project/wmongo/
- Suite Wisrovi: https://wisrovi.dev
