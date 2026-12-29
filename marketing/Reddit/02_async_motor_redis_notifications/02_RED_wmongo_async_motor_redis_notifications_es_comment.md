Versión en español — PyMongo Sync + Motor Async y Notificaciones Redis Pub/Sub en wmongo v1.1.0

Hacer polling a MongoDB para detectar cambios desperdicia conexiones y CPU. wmongo v1.1.0 unifica PyMongo síncrono (`WMongo`) y Motor asíncrono (`WMongoAsync`) con caché Redis opcional (TTL 300s) y Pub/Sub vía `RedisQueueManager` en `wmongo:notifications:changes`.

**Arquitectura y compromiso de diseño:**
`WMongo` (479 LOC) envuelve `MongoClient` y `WMongoAsync` (277 LOC) envuelve `AsyncIOMotorClient` con una interfaz CRUD equivalente (`insert`, `find`, `update`, `delete`). Si se configuran `redis_host`, `redis_port` y `redis_db`, ambos cachean `insert` y `find` en Redis con `ex=300` (TTL 300s). Con `enable_notifications=True`, publican eventos JSON (`insert`, `update`, `delete`) vía `wredis.queue.RedisQueueManager` en `wmongo:notifications:changes`, consumibles con `listen_notifications()`.

¿Por qué integrar `wredis.queue.RedisQueueManager` como dependencia opcional? Los servicios sin Redis ejecutan `WMongo` y `WMongoAsync` sin fallos (con aviso `loguru` si falta `wredis` o Redis no responde), y los microservicios orientados a eventos obtienen streams inmediatos sin configurar replica-set oplog.

**Aspectos destacados verificados:**
1. Motor dual: WMongo (PyMongo, 479 LOC) + WMongoAsync (AsyncIOMotorClient, 277 LOC)
2. Caché Redis con ex=300 (TTL 300s) en operaciones insert() y find()
3. Mutaciones orientadas a eventos vía wredis.queue.RedisQueueManager en 'wmongo:notifications:changes'

**Instalación:** `pip install wmongo`

**Inicio rápido:**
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

Gráficos de arquitectura: https://raw.githubusercontent.com/wisrovi/wmongo/main/marketing/assets/charts/02_async_motor_redis_notifications.png | https://raw.githubusercontent.com/wisrovi/wmongo/main/marketing/assets/charts/01_pydantic_multi_table_nested_crud.png

¿Preferís Change Streams de MongoDB (que exigen replica set) o hooks Redis Pub/Sub en la capa de datos para eventos entre microservicios?

Autor: William Steve Rodriguez Villamizar (Wisrovi) · https://orcid.org/0009-0005-0710-1861 | Suite Wisrovi | Repo: https://github.com/wisrovi/wmongo | PyPI: https://pypi.org/project/wmongo/ | Suite: https://wisrovi.dev
