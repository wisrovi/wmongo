Hacer polling a MongoDB para detectar cambios desperdicia conexiones y CPU. wmongo v1.1.0 unifica PyMongo síncrono (`WMongo`) y Motor asíncrono (`WMongoAsync`) con caché Redis opcional (TTL 300s) y Pub/Sub vía `RedisQueueManager` en `wmongo:notifications:changes`.

`WMongo` (479 LOC) envuelve `MongoClient` y `WMongoAsync` (277 LOC) envuelve `AsyncIOMotorClient` con una interfaz CRUD equivalente (`insert`, `find`, `update`, `delete`). Si se configuran `redis_host`, `redis_port` y `redis_db`, ambos cachean `insert` y `find` en Redis con `ex=300` (TTL 300s). Con `enable_notifications=True`, publican eventos JSON (`insert`, `update`, `delete`) vía `wredis.queue.RedisQueueManager` en `wmongo:notifications:changes`, consumibles con `listen_notifications()`.

¿Por qué integrar `wredis.queue.RedisQueueManager` como dependencia opcional? Los servicios sin Redis ejecutan `WMongo` y `WMongoAsync` sin fallos (con aviso `loguru` si falta `wredis` o Redis no responde), y los microservicios orientados a eventos obtienen streams inmediatos sin configurar replica-set oplog.

▸ Motor dual: WMongo (PyMongo, 479 LOC) + WMongoAsync (AsyncIOMotorClient, 277 LOC)
▸ Caché Redis con ex=300 (TTL 300s) en operaciones insert() y find()
▸ Mutaciones orientadas a eventos vía wredis.queue.RedisQueueManager en 'wmongo:notifications:changes'

Instala: pip install wmongo

Pruébalo y verifícalo en 10 segundos:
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

Desliza la guía técnica A6 de 7 diapositivas adjunta (companion_es.pdf) para ver el diagrama de arquitectura, ambos gráficos verificados y las referencias de Suite Wisrovi.

❓ ¿Preferís Change Streams de MongoDB (que exigen replica set) o hooks Redis Pub/Sub en la capa de datos para eventos entre microservicios?

Autor: William Steve Rodriguez Villamizar (Wisrovi)
🔗 Repositorio GitHub, paquete PyPI, portal Suite Wisrovi y ORCID en el primer comentario y en la Diapositiva 7 del PDF adjunto.

#Python #Motor #Redis #MongoDB #SuiteWisrovi
