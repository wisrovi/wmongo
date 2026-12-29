🧵 1/4 Security in Python MongoDB layers is often bolted on late. wmongo v1.1.0 ships Fernet encrypt()/decrypt(), PyJWT HS256 TokenManager, has_permission() RBAC, and read_only=True write guards.

[Attach chart: marketing/assets/charts/03_fernet_jwt_rbac_forensic_schema.png]

2/4 ForensicModel (7 audit fields) auto-enables the forensic flag in controller.py (3 pytest checks pass; CRUD _forensic_audit_log auto-write is not yet wired). Try: pip install wmongo

[Attach chart: marketing/assets/charts/01_pydantic_multi_table_nested_crud.png]

3/4 MIT · wmongo v1.1.0 · Suite Wisrovi (Wisrovi)
📦 pip install wmongo
⭐ https://github.com/wisrovi/wmongo
🐍 https://pypi.org/project/wmongo/
🌐 https://wisrovi.dev
🆔 https://orcid.org/0009-0005-0710-1861
#Python #Security #MongoDB #JWT #WisroviSuite

4/4 ❓ Do you enforce field-level encryption and collection RBAC inside your Python data-access wrapper or in an external API gateway?
