🧵 1/4 Las escrituras accidentales desde workers de solo lectura rompen colecciones MongoDB. wmongo v1.1.0 integra RBAC has_permission(user_id, collection) y guardias read_only=True en WMongo.

[Adjuntar gráfico: marketing/assets/charts/04_rbac_permissions_readonly_guard.png]

2/4 read_only=True lanza PermissionError en insert/update/delete manteniendo find(), y __enter__/__exit__ ejecuta close() al salir. Instala: pip install wmongo

[Adjuntar gráfico: marketing/assets/charts/03_fernet_jwt_rbac_forensic_schema.png]

3/4 MIT · wmongo v1.1.0 · Suite Wisrovi (Wisrovi)
📦 pip install wmongo
⭐ https://github.com/wisrovi/wmongo
🐍 https://pypi.org/project/wmongo/
🌐 https://wisrovi.dev
🆔 https://orcid.org/0009-0005-0710-1861
#Python #MongoDB #RBAC #Seguridad #SuiteWisrovi

4/4 ❓ ¿Aplicáis la protección de solo lectura en el wrapper Python o dependéis únicamente de los roles de usuario en MongoDB?
