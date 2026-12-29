# Claves Caché Redis ex=300s y DTOs Pydantic en 5 Niveles en wmongo v1.1.0
## Inmersión Arquitectónica: Los documentos MongoDB profundamente anidados y las consultas `find()` repetidas exigen validación estricta y claves de caché predecibles. wmongo v1.1.0 combina claves Redis `ex=300`s (`cache:{collection}:{id}` y `cache:{collection}:{query}`) con un DTO Pydantic de 5 niveles (`Company` -> `GeoCoordinates`, 17 campos).

*Por William Steve Rodriguez Villamizar (Wisrovi) · https://orcid.org/0009-0005-0710-1861 · Suite Wisrovi*

### 1. El Dilema Técnico
Los documentos anidados (`Company -> Department -> Manager -> ContactInfo -> Address -> GeoCoordinates`) derivan en diccionarios sin tipos, mientras una caché Redis improvisada genera claves inconsistentes sin TTL definido.

Usar claves deterministas `cache:{collection}:{id}` y `cache:{collection}:{query}` con `ex=300` mantiene la caché Redis opcional y transparente (`use_cache=True` solo si `ping()` responde), mientras `model_dump()` entrega diccionarios validados a MongoDB.

![Claves Caché Redis ex=300s y DTO Pydantic Anidado en 5 Niveles (17 Campos)](https://raw.githubusercontent.com/wisrovi/wmongo/main/marketing/assets/charts/05_redis_ttl_cache_5level_nested_dto.png)

### 2. Implementación Interna y Verificación
Tanto `WMongo` como `WMongoAsync` serializan con `json.dumps()` y guardan en Redis con `ex=300` (TTL 300s) bajo `cache:{collection}:{inserted_id}` en `insert()` y `cache:{collection}:{str(query)}` en `find()`. A su vez, `examples/wmongo_nested_crud/dto/company.py` modela 6 clases Pydantic en 5 niveles (17 campos tipados), probadas en 4 scripts CRUD (`01_create.py` a `04_delete_by_nested_query.py`) con consultas dot-notation como `department.manager.contact.address.geo.lat`.

```python
from examples.wmongo_nested_crud.dto import (
    Address, Company, ContactInfo, Department, GeoCoordinates, Manager
)
from wmongo import WMongo

company = Company(
    company_name="TechCorp", department=Department(
        name="IA", budget=5e6, manager=Manager(
            name="Dra. Connor", title="VP", contact=ContactInfo(
                email="ia@techcorp.com", phone="+1-555-0199",
                address=Address(street="100 Way", city="SF", country="USA",
                                geo=GeoCoordinates(lat=37.7749, lon=-122.4194))))))
with WMongo(database="mydb", redis_host="localhost", redis_port=6379, redis_db=0) as wm:
    wm.insert("companies", company.model_dump())  # cache:companies:<id> ex=300
    hits = wm.find("companies", {"department.manager.contact.address.city": "SF"})
```

![WMongo Sync vs WMongoAsync (Motor) y Arquitectura Redis Pub/Sub](https://raw.githubusercontent.com/wisrovi/wmongo/main/marketing/assets/charts/02_async_motor_redis_notifications.png)

### 3. Logros Clave de Ingeniería (Hechos Verificados del Repo)
1. **Claves Redis deterministas con TTL ex=300s: cache:{collection}:{id} en insert() y cache:{collection}:{query} en find()**
2. **DTO Pydantic de 5 niveles (Company->Department->Manager->ContactInfo->Address->GeoCoordinates, 17 campos)**
3. **4 scripts completos en examples/wmongo_nested_crud/ con consultas MongoDB por ruta dot-notation**

> **Pregunta Técnica Abierta:** ¿Cómo estructuráis las claves de caché Redis para consultas MongoDB anidadas: por filtro serializado o firma hash de la consulta?

---
*Instala: `pip install wmongo` · Explora [wisrovi/wmongo](https://github.com/wisrovi/wmongo) · PyPI: [wmongo](https://pypi.org/project/wmongo/) · Suite Wisrovi: [wisrovi.dev](https://wisrovi.dev)*
