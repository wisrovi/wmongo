Data-layer security often gets bolted on as scattered middleware. wmongo v1.1.0 ships built-in Fernet symmetric encryption, JWT HS256 `TokenManager`, collection-level RBAC (`has_permission`), `read_only` write guards, and `ForensicModel` audit schema support.

In `wmongo/wmongo/controller.py` and `jwt.py`, `WMongo` exposes `encrypt()`/`decrypt()` backed by `cryptography.fernet.Fernet`, `TokenManager.generate_token()`/`verify_token()` using PyJWT `HS256` (default `expires_in=3600`s), `has_permission(user_id, collection)` against the `roles` collection, and `read_only=True` raising `PermissionError` on `insert`/`update`/`delete`. `ForensicModel` defines 7 audit fields (`create_by`, `create_in`, `update_by`, `update_in`, `delete_by`, `delete_in`, `status`) and `forensic` flag propagation is verified in `tests/test_ghost_audit.py` (explicitly noting that CRUD methods do not auto-write `_forensic_audit_log` yet).

Keeping `forensic=False` by default preserves 100% backward compatibility for plain `BaseModel` classes while subclasses of `ForensicModel` automatically set `repo.forensic = True` across single and multi-table registries.

▸ Built-in Fernet symmetric encrypt()/decrypt() + PyJWT HS256 TokenManager (expires_in=3600s)
▸ Collection-level RBAC via has_permission(user_id, collection) + read_only=True PermissionError guard
▸ ForensicModel (7 audit fields) & forensic flag auto-detection in controller.py (tested in test_ghost_audit.py)

Install: pip install wmongo

Try & verify in 10 seconds:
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

Swipe through the attached 7-slide A6 engineering guide (companion_en.pdf) for the architecture diagram, both verified charts, and full Wisrovi Suite references.

❓ Do you enforce field-level encryption and collection RBAC inside your Python data-access wrapper or in an external API gateway?

Author: William Steve Rodriguez Villamizar (Wisrovi)
🔗 GitHub repo, PyPI package, Wisrovi Suite portal & ORCID in the first comment and Slide 7 of the attached PDF.

#Python #Security #MongoDB #JWT #WisroviSuite
