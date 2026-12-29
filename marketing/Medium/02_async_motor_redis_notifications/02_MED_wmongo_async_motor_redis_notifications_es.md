# PyMongo Sync + Motor Async y Notificaciones Redis Pub/Sub en wmongo v1.1.0
## Inmersión Arquitectónica: Hacer polling a MongoDB para detectar cambios desperdicia conexiones y CPU. wmongo v1.1.0 unifica PyMongo síncrono (`WMongo`) y Motor asíncrono (`WMongoAsync`) con caché Redis opcional (TTL 300s) y Pub/Sub vía `RedisQueueManager` en `wmongo:notifications:changes`.

*Por William Steve Rodriguez Villamizar (Wisrovi) · https://orcid.org/0009-0005-0710-1861 · Suite Wisrovi*

### 1. El Dilema Técnico
Los equipos suelen mantener código repetido para scripts síncronos, microservicios asíncronos Motor/FastAPI, caché Redis y notificaciones de cambio, duplicando claves y manejo de errores.

¿Por qué integrar `wredis.queue.RedisQueueManager` como dependencia opcional? Los servicios sin Redis ejecutan `WMongo` y `WMongoAsync` sin fallos (con aviso `loguru` si falta `wredis` o Redis no responde), y los microservicios orientados a eventos obtienen streams inmediatos sin configurar replica-set oplog.

![WMongo Sync vs WMongoAsync (Motor) y Arquitectura Redis Pub/Sub](https://raw.githubusercontent.com/wisrovi/wmongo/main/marketing/assets/charts/02_async_motor_redis_notifications.png)

### 2. Implementación Interna y Verificación
`WMongo` (479 LOC) envuelve `MongoClient` y `WMongoAsync` (277 LOC) envuelve `AsyncIOMotorClient` con una interfaz CRUD equivalente (`insert`, `find`, `update`, `delete`). Si se configuran `redis_host`, `redis_port` y `redis_db`, ambos cachean `insert` y `find` en Redis con `ex=300` (TTL 300s). Con `enable_notifications=True`, publican eventos JSON (`insert`, `update`, `delete`) vía `wredis.queue.RedisQueueManager` en `wmongo:notifications:changes`, consumibles con `listen_notifications()`.

```python
import asyncio
from wmongo import WMongoAsync

async def run_async_crud():
    async with WMongoAsync(
        database="mydb",
        enable_notifications=True,
        redis_host="localhost",
        redis_port=6379,
        redis_db=0,
    ) as db:
        doc_id = await db.insert("users", {"name": "Ada", "role": "ai"})
        rows = await db.find("users", {"name": "Ada"})
        return doc_id, len(rows)

asyncio.run(run_async_crud())
```

![Esquema Pydantic Anidado en 5 Niveles y Registro Multi-Tabla (wmongo v1.1.0)](https://raw.githubusercontent.com/wisrovi/wmongo/main/marketing/assets/charts/01_pydantic_multi_table_nested_crud.png)

### 3. Logros Clave de Ingeniería (Hechos Verificados del Repo)
1. **Motor dual: WMongo (PyMongo, 479 LOC) + WMongoAsync (AsyncIOMotorClient, 277 LOC)**
2. **Caché Redis con ex=300 (TTL 300s) en operaciones insert() y find()**
3. **Mutaciones orientadas a eventos vía wredis.queue.RedisQueueManager en 'wmongo:notifications:changes'**

> **Pregunta Técnica Abierta:** ¿Preferís Change Streams de MongoDB (que exigen replica set) o hooks Redis Pub/Sub en la capa de datos para eventos entre microservicios?

---
*Instala: `pip install wmongo` · Explora [wisrovi/wmongo](https://github.com/wisrovi/wmongo) · PyPI: [wmongo](https://pypi.org/project/wmongo/) · Suite Wisrovi: [wisrovi.dev](https://wisrovi.dev)*
