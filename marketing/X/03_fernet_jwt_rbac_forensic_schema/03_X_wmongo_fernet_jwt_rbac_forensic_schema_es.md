🧵 1/4 La seguridad en capas MongoDB suele añadirse tarde. wmongo v1.1.0 incluye Fernet encrypt()/decrypt(), TokenManager PyJWT HS256, RBAC has_permission() y protección read_only=True.

[Adjuntar gráfico: marketing/assets/charts/03_fernet_jwt_rbac_forensic_schema.png]

2/4 ForensicModel (7 campos) activa el flag forensic en controller.py (3 checks pytest pasan; escritura automática _forensic_audit_log aún pendiente). Prueba: pip install wmongo

[Adjuntar gráfico: marketing/assets/charts/01_pydantic_multi_table_nested_crud.png]

3/4 MIT · wmongo v1.1.0 · Suite Wisrovi (Wisrovi)
📦 pip install wmongo
⭐ https://github.com/wisrovi/wmongo
🐍 https://pypi.org/project/wmongo/
🌐 https://wisrovi.dev
🆔 https://orcid.org/0009-0005-0710-1861
#Python #Seguridad #MongoDB #JWT #SuiteWisrovi

4/4 ❓ ¿Aplicáis el cifrado de campos y el RBAC por colección dentro del wrapper de datos Python o en un API gateway externo?
