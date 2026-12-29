---
title: "Sync PyMongo + Async Motor & Real-Time Redis Pub/Sub in wmongo v1.1.0"
published: false
tags: python, asyncio, mongodb, redis
---

# Sync PyMongo + Async Motor & Real-Time Redis Pub/Sub in wmongo v1.1.0

Polling MongoDB for document mutations wastes connections and CPU. wmongo v1.1.0 unifies synchronous PyMongo (`WMongo`) and asynchronous Motor (`WMongoAsync`) with optional Redis caching (300s TTL) and `RedisQueueManager` Pub/Sub on `wmongo:notifications:changes`.

*By William Steve Rodriguez Villamizar (Wisrovi) · https://orcid.org/0009-0005-0710-1861 · Wisrovi Suite*

![WMongo Sync vs WMongoAsync (Motor) & Redis Pub/Sub Architecture](https://raw.githubusercontent.com/wisrovi/wmongo/main/marketing/assets/charts/02_async_motor_redis_notifications.png)

## Architecture & Trade-off
`WMongo` (479 LOC) wraps `MongoClient` while `WMongoAsync` (277 LOC) wraps `AsyncIOMotorClient` with an identical CRUD surface (`insert`, `find`, `update`, `delete`). When `redis_host`, `redis_port`, and `redis_db` are supplied, both clients cache `insert` and `find` results in Redis with `ex=300` (300s TTL). Enabling `enable_notifications=True` publishes JSON mutation events (`insert`, `update`, `delete`) via `wredis.queue.RedisQueueManager` to `wmongo:notifications:changes`, consumed via `listen_notifications()`.

Why integrate `wredis.queue.RedisQueueManager` as an optional dependency? Services without Redis still run `WMongo` and `WMongoAsync` cleanly (falling back with a `loguru` warning if `wredis` is absent or Redis is unreachable), while event-driven microservices get instant mutation streams without MongoDB replica-set oplog setup.

![5-Level Nested Pydantic Schema & Multi-Table Registry (wmongo v1.1.0)](https://raw.githubusercontent.com/wisrovi/wmongo/main/marketing/assets/charts/01_pydantic_multi_table_nested_crud.png)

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

## Why This Architecture Matters
- **Dual engine: WMongo (PyMongo, 479 LOC) + WMongoAsync (AsyncIOMotorClient, 277 LOC)**
- **Redis read/write cache with ex=300 (300s TTL) on insert() and find() operations**
- **Event-driven mutations via wredis.queue.RedisQueueManager on channel 'wmongo:notifications:changes'**
- **Graceful fallback when Redis or wredis is unavailable (non-blocking warning via loguru)**

**Install:** `pip install wmongo`

**Question for the community:** Do you prefer MongoDB Change Streams (requiring a replica set) or Redis Pub/Sub hooks at the data-access layer for microservice events?

- GitHub: https://github.com/wisrovi/wmongo
- PyPI: https://pypi.org/project/wmongo/
- Wisrovi Suite: https://wisrovi.dev
