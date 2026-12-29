# Fernet Encryption, JWT HS256, RBAC & ForensicModel in wmongo v1.1.0
## Architectural Deep Dive: Data-layer security often gets bolted on as scattered middleware. wmongo v1.1.0 ships built-in Fernet symmetric encryption, JWT HS256 `TokenManager`, collection-level RBAC (`has_permission`), `read_only` write guards, and `ForensicModel` audit schema support.

*By William Steve Rodriguez Villamizar (Wisrovi) · https://orcid.org/0009-0005-0710-1861 · Wisrovi Suite*

### 1. The Technical Dilemma
Microservices need consistent field encryption, token verification, read-only replicas, and standardized audit fields without every developer reimplementing cryptography, JWT decoding, and role lookups.

Keeping `forensic=False` by default preserves 100% backward compatibility for plain `BaseModel` classes while subclasses of `ForensicModel` automatically set `repo.forensic = True` across single and multi-table registries.

![Fernet Encryption, JWT HS256, RBAC & ForensicModel Surface](https://raw.githubusercontent.com/wisrovi/wmongo/main/marketing/assets/charts/03_fernet_jwt_rbac_forensic_schema.png)

### 2. Internal Implementation & Verification
In `wmongo/wmongo/controller.py` and `jwt.py`, `WMongo` exposes `encrypt()`/`decrypt()` backed by `cryptography.fernet.Fernet`, `TokenManager.generate_token()`/`verify_token()` using PyJWT `HS256` (default `expires_in=3600`s), `has_permission(user_id, collection)` against the `roles` collection, and `read_only=True` raising `PermissionError` on `insert`/`update`/`delete`. `ForensicModel` defines 7 audit fields (`create_by`, `create_in`, `update_by`, `update_in`, `delete_by`, `delete_in`, `status`) and `forensic` flag propagation is verified in `tests/test_ghost_audit.py` (explicitly noting that CRUD methods do not auto-write `_forensic_audit_log` yet).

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

![5-Level Nested Pydantic Schema & Multi-Table Registry (wmongo v1.1.0)](https://raw.githubusercontent.com/wisrovi/wmongo/main/marketing/assets/charts/01_pydantic_multi_table_nested_crud.png)

### 3. Key Engineering Highlights (Verified Repo Facts)
1. **Built-in Fernet symmetric encrypt()/decrypt() + PyJWT HS256 TokenManager (expires_in=3600s)**
2. **Collection-level RBAC via has_permission(user_id, collection) + read_only=True PermissionError guard**
3. **ForensicModel (7 audit fields) & forensic flag auto-detection in controller.py (tested in test_ghost_audit.py)**

> **Open Technical Question:** Do you enforce field-level encryption and collection RBAC inside your Python data-access wrapper or in an external API gateway?

---
*Install: `pip install wmongo` · Explore [wisrovi/wmongo](https://github.com/wisrovi/wmongo) · PyPI: [wmongo](https://pypi.org/project/wmongo/) · Wisrovi Suite: [wisrovi.dev](https://wisrovi.dev)*
