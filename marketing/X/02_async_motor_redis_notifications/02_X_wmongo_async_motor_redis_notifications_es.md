🧵 1/4 Hacer polling a MongoDB desperdicia conexiones. wmongo v1.1.0 une WMongo (PyMongo) y WMongoAsync (Motor) con caché Redis opcional (ex=300s) y Pub/Sub vía RedisQueueManager.

[Adjuntar gráfico: marketing/assets/charts/02_async_motor_redis_notifications.png]

2/4 Cada insert/update/delete emite eventos JSON a 'wmongo:notifications:changes' con degradación segura si falta Redis/wredis. Prueba: pip install wmongo

[Adjuntar gráfico: marketing/assets/charts/01_pydantic_multi_table_nested_crud.png]

3/4 MIT · wmongo v1.1.0 · Suite Wisrovi (Wisrovi)
📦 pip install wmongo
⭐ https://github.com/wisrovi/wmongo
🐍 https://pypi.org/project/wmongo/
🌐 https://wisrovi.dev
🆔 https://orcid.org/0009-0005-0710-1861
#Python #Motor #Redis #MongoDB #SuiteWisrovi

4/4 ❓ ¿Preferís Change Streams de MongoDB (que exigen replica set) o hooks Redis Pub/Sub en la capa de datos para eventos entre microservicios?
