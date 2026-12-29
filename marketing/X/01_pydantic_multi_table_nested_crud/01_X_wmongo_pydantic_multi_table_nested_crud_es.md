🧵 1/4 Los dicts crudos de PyMongo dispersan colecciones. wmongo v1.1.0 añade un registro multi-tabla Pydantic: WMongo(models=[User, Product]) con accesos app[User], app['user'] y app.user.

[Adjuntar gráfico: marketing/assets/charts/01_pydantic_multi_table_nested_crud.png]

2/4 Incluye suite Pydantic de 5 niveles (Company->Department->Manager->ContactInfo->Address->GeoCoordinates, 17 campos), 4 suites de ejemplos (14 scripts) y 5 tests pytest. Instala: pip install wmongo

[Adjuntar gráfico: marketing/assets/charts/02_async_motor_redis_notifications.png]

3/4 MIT · wmongo v1.1.0 · Suite Wisrovi (Wisrovi)
📦 pip install wmongo
⭐ https://github.com/wisrovi/wmongo
🐍 https://pypi.org/project/wmongo/
🌐 https://wisrovi.dev
🆔 https://orcid.org/0009-0005-0710-1861
#Python #MongoDB #Pydantic #OpenSource #SuiteWisrovi

4/4 ❓ ¿Cómo organizáis modelos Pydantic multi-colección en MongoDB: registros centralizados o clases DAO por colección?
