---
title: "Cifrado Fernet, JWT HS256, RBAC y ForensicModel en wmongo v1.1.0"
published: false
tags: python, security, mongodb, spanish
---

# Cifrado Fernet, JWT HS256, RBAC y ForensicModel en wmongo v1.1.0

La seguridad en la capa de datos suele añadirse tarde como middleware disperso. wmongo v1.1.0 incluye cifrado simétrico Fernet, `TokenManager` JWT HS256, RBAC por colección (`has_permission`), modo `read_only` y soporte de esquema `ForensicModel`.

*Por William Steve Rodriguez Villamizar (Wisrovi) · https://orcid.org/0009-0005-0710-1861 · Suite Wisrovi*

![Cifrado Fernet, JWT HS256, RBAC y Superficie ForensicModel](https://raw.githubusercontent.com/wisrovi/wmongo/main/marketing/assets/charts/03_fernet_jwt_rbac_forensic_schema.png)

## Arquitectura y Compromiso de Diseño
En `wmongo/wmongo/controller.py` y `jwt.py`, `WMongo` expone `encrypt()`/`decrypt()` con `cryptography.fernet.Fernet`, `TokenManager.generate_token()`/`verify_token()` con PyJWT `HS256` (`expires_in=3600`s por defecto), `has_permission(user_id, collection)` sobre la colección `roles` y `read_only=True` lanzando `PermissionError` en `insert`/`update`/`delete`. `ForensicModel` define 7 campos de auditoría (`create_by`, `create_in`, `update_by`, `update_in`, `delete_by`, `delete_in`, `status`) y la propagación del flag `forensic` está verificada en `tests/test_ghost_audit.py` (aclarando que el CRUD aún no escribe `_forensic_audit_log` automáticamente).

Mantener `forensic=False` por defecto garantiza 100% de retrocompatibilidad para `BaseModel` estándar, mientras que las subclases de `ForensicModel` activan `repo.forensic = True` automáticamente en registros simples y multi-tabla.

![Esquema Pydantic Anidado en 5 Niveles y Registro Multi-Tabla (wmongo v1.1.0)](https://raw.githubusercontent.com/wisrovi/wmongo/main/marketing/assets/charts/01_pydantic_multi_table_nested_crud.png)

```python
from wmongo import ForensicModel, WMongo
from wmongo.wmongo.controller import TokenManager

class AuditUser(ForensicModel):
    name: str
    email: str

repo = WMongo(model=AuditUser, read_only=True)
assert repo.forensic is True
token = TokenManager.generate_token("u_42", "admin")
claims = TokenManager.verify_token(token)
cipher = repo.encrypt("sensitive@example.com")
plain = repo.decrypt(cipher)
assert claims["role"] == "admin" and plain == "sensitive@example.com"
```

## Por qué esta arquitectura marca la diferencia
- **Cifrado simétrico Fernet encrypt()/decrypt() + TokenManager PyJWT HS256 (expires_in=3600s)**
- **RBAC por colección vía has_permission(user_id, collection) + protección read_only=True (PermissionError)**
- **ForensicModel (7 campos) y autodetección del flag forensic en controller.py (verificado en test_ghost_audit.py)**
- **Transparencia técnica: ForensicModel y el flag forensic existen en controller.py (escritura automática en _forensic_audit_log pendiente)**

**Instalación:** `pip install wmongo`

**Pregunta para la comunidad:** ¿Aplicáis el cifrado de campos y el RBAC por colección dentro del wrapper de datos Python o en un API gateway externo?

- GitHub: https://github.com/wisrovi/wmongo
- PyPI: https://pypi.org/project/wmongo/
- Suite Wisrovi: https://wisrovi.dev
