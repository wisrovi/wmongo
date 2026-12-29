# Sync PyMongo + Async Motor & Real-Time Redis Pub/Sub in wmongo v1.1.0
## Architectural Deep Dive: Polling MongoDB for document mutations wastes connections and CPU. wmongo v1.1.0 unifies synchronous PyMongo (`WMongo`) and asynchronous Motor (`WMongoAsync`) with optional Redis caching (300s TTL) and `RedisQueueManager` Pub/Sub on `wmongo:notifications:changes`.

*By William Steve Rodriguez Villamizar (Wisrovi) · https://orcid.org/0009-0005-0710-1861 · Wisrovi Suite*

### 1. The Technical Dilemma
Teams often maintain separate boilerplate for sync scripts, async FastAPI/Motor microservices, Redis read-through caching, and change notifications—leading to inconsistent cache keys and duplicated error handling.

Why integrate `wredis.queue.RedisQueueManager` as an optional dependency? Services without Redis still run `WMongo` and `WMongoAsync` cleanly (falling back with a `loguru` warning if `wredis` is absent or Redis is unreachable), while event-driven microservices get instant mutation streams without MongoDB replica-set oplog setup.

![WMongo Sync vs WMongoAsync (Motor) & Redis Pub/Sub Architecture](https://raw.githubusercontent.com/wisrovi/wmongo/main/marketing/assets/charts/02_async_motor_redis_notifications.png)

### 2. Internal Implementation & Verification
`WMongo` (479 LOC) wraps `MongoClient` while `WMongoAsync` (277 LOC) wraps `AsyncIOMotorClient` with an identical CRUD surface (`insert`, `find`, `update`, `delete`). When `redis_host`, `redis_port`, and `redis_db` are supplied, both clients cache `insert` and `find` results in Redis with `ex=300` (300s TTL). Enabling `enable_notifications=True` publishes JSON mutation events (`insert`, `update`, `delete`) via `wredis.queue.RedisQueueManager` to `wmongo:notifications:changes`, consumed via `listen_notifications()`.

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

![5-Level Nested Pydantic Schema & Multi-Table Registry (wmongo v1.1.0)](https://raw.githubusercontent.com/wisrovi/wmongo/main/marketing/assets/charts/01_pydantic_multi_table_nested_crud.png)

### 3. Key Engineering Highlights (Verified Repo Facts)
1. **Dual engine: WMongo (PyMongo, 479 LOC) + WMongoAsync (AsyncIOMotorClient, 277 LOC)**
2. **Redis read/write cache with ex=300 (300s TTL) on insert() and find() operations**
3. **Event-driven mutations via wredis.queue.RedisQueueManager on channel 'wmongo:notifications:changes'**

> **Open Technical Question:** Do you prefer MongoDB Change Streams (requiring a replica set) or Redis Pub/Sub hooks at the data-access layer for microservice events?

---
*Install: `pip install wmongo` · Explore [wisrovi/wmongo](https://github.com/wisrovi/wmongo) · PyPI: [wmongo](https://pypi.org/project/wmongo/) · Wisrovi Suite: [wisrovi.dev](https://wisrovi.dev)*
