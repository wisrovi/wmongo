La seguridad en la capa de datos suele añadirse tarde como middleware disperso. wmongo v1.1.0 incluye cifrado simétrico Fernet, `TokenManager` JWT HS256, RBAC por colección (`has_permission`), modo `read_only` y soporte de esquema `ForensicModel`.

En `wmongo/wmongo/controller.py` y `jwt.py`, `WMongo` expone `encrypt()`/`decrypt()` con `cryptography.fernet.Fernet`, `TokenManager.generate_token()`/`verify_token()` con PyJWT `HS256` (`expires_in=3600`s por defecto), `has_permission(user_id, collection)` sobre la colección `roles` y `read_only=True` lanzando `PermissionError` en `insert`/`update`/`delete`. `ForensicModel` define 7 campos de auditoría (`create_by`, `create_in`, `update_by`, `update_in`, `delete_by`, `delete_in`, `status`) y la propagación del flag `forensic` está verificada en `tests/test_ghost_audit.py` (aclarando que el CRUD aún no escribe `_forensic_audit_log` automáticamente).

Mantener `forensic=False` por defecto garantiza 100% de retrocompatibilidad para `BaseModel` estándar, mientras que las subclases de `ForensicModel` activan `repo.forensic = True` automáticamente en registros simples y multi-tabla.

▸ Cifrado simétrico Fernet encrypt()/decrypt() + TokenManager PyJWT HS256 (expires_in=3600s)
▸ RBAC por colección vía has_permission(user_id, collection) + protección read_only=True (PermissionError)
▸ ForensicModel (7 campos) y autodetección del flag forensic en controller.py (verificado en test_ghost_audit.py)

Instala: pip install wmongo

Pruébalo y verifícalo en 10 segundos:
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

Desliza la guía técnica A6 de 7 diapositivas adjunta (companion_es.pdf) para ver el diagrama de arquitectura, ambos gráficos verificados y las referencias de Suite Wisrovi.

❓ ¿Aplicáis el cifrado de campos y el RBAC por colección dentro del wrapper de datos Python o en un API gateway externo?

Autor: William Steve Rodriguez Villamizar (Wisrovi)
🔗 Repositorio GitHub, paquete PyPI, portal Suite Wisrovi y ORCID en el primer comentario y en la Diapositiva 7 del PDF adjunto.

#Python #Seguridad #MongoDB #JWT #SuiteWisrovi
