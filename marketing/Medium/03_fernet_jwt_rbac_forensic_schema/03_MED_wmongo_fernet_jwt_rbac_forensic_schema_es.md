# Cifrado Fernet, JWT HS256, RBAC y ForensicModel en wmongo v1.1.0
## Inmersión Arquitectónica: La seguridad en la capa de datos suele añadirse tarde como middleware disperso. wmongo v1.1.0 incluye cifrado simétrico Fernet, `TokenManager` JWT HS256, RBAC por colección (`has_permission`), modo `read_only` y soporte de esquema `ForensicModel`.

*Por William Steve Rodriguez Villamizar (Wisrovi) · https://orcid.org/0009-0005-0710-1861 · Suite Wisrovi*

### 1. El Dilema Técnico
Los microservicios necesitan cifrado de campos, verificación de tokens, protección de solo lectura y campos de auditoría estandarizados sin reimplementar criptografía ni consultas de roles en cada servicio.

Mantener `forensic=False` por defecto garantiza 100% de retrocompatibilidad para `BaseModel` estándar, mientras que las subclases de `ForensicModel` activan `repo.forensic = True` automáticamente en registros simples y multi-tabla.

![Cifrado Fernet, JWT HS256, RBAC y Superficie ForensicModel](https://raw.githubusercontent.com/wisrovi/wmongo/main/marketing/assets/charts/03_fernet_jwt_rbac_forensic_schema.png)

### 2. Implementación Interna y Verificación
En `wmongo/wmongo/controller.py` y `jwt.py`, `WMongo` expone `encrypt()`/`decrypt()` con `cryptography.fernet.Fernet`, `TokenManager.generate_token()`/`verify_token()` con PyJWT `HS256` (`expires_in=3600`s por defecto), `has_permission(user_id, collection)` sobre la colección `roles` y `read_only=True` lanzando `PermissionError` en `insert`/`update`/`delete`. `ForensicModel` define 7 campos de auditoría (`create_by`, `create_in`, `update_by`, `update_in`, `delete_by`, `delete_in`, `status`) y la propagación del flag `forensic` está verificada en `tests/test_ghost_audit.py` (aclarando que el CRUD aún no escribe `_forensic_audit_log` automáticamente).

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

![Esquema Pydantic Anidado en 5 Niveles y Registro Multi-Tabla (wmongo v1.1.0)](https://raw.githubusercontent.com/wisrovi/wmongo/main/marketing/assets/charts/01_pydantic_multi_table_nested_crud.png)

### 3. Logros Clave de Ingeniería (Hechos Verificados del Repo)
1. **Cifrado simétrico Fernet encrypt()/decrypt() + TokenManager PyJWT HS256 (expires_in=3600s)**
2. **RBAC por colección vía has_permission(user_id, collection) + protección read_only=True (PermissionError)**
3. **ForensicModel (7 campos) y autodetección del flag forensic en controller.py (verificado en test_ghost_audit.py)**

> **Pregunta Técnica Abierta:** ¿Aplicáis el cifrado de campos y el RBAC por colección dentro del wrapper de datos Python o en un API gateway externo?

---
*Instala: `pip install wmongo` · Explora [wisrovi/wmongo](https://github.com/wisrovi/wmongo) · PyPI: [wmongo](https://pypi.org/project/wmongo/) · Suite Wisrovi: [wisrovi.dev](https://wisrovi.dev)*
