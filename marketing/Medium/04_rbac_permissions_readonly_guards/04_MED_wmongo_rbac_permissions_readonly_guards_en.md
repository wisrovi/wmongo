# Collection RBAC, read_only Guards & Context Lifecycle in wmongo v1.1.0
## Architectural Deep Dive: Accidental writes from analytics workers or unauthorized collection reads are classic MongoDB failure modes. wmongo v1.1.0 builds `has_permission(user_id, collection)`, `read_only=True` write guards, and `__enter__`/`__exit__` lifecycle cleanup directly into `WMongo`.

*By William Steve Rodriguez Villamizar (Wisrovi) · https://orcid.org/0009-0005-0710-1861 · Wisrovi Suite*

### 1. The Technical Dilemma
Teams often scatter role checks and read-only flags across FastAPI dependencies or cron scripts, leaving write paths (`insert`, `update`, `delete`) exposed when a service only needs read access or lacks explicit collection permissions.

Enforcing `read_only=True` at the `WMongo` wrapper level (`insert`/`update`/`delete`) and keeping `has_permission()` as an explicit boolean gate lets callers fail fast with `PermissionError` without duplicating MongoDB role-lookup boilerplate.

![RBAC has_permission(), read_only Write Guards & Context Manager](https://raw.githubusercontent.com/wisrovi/wmongo/main/marketing/assets/charts/04_rbac_permissions_readonly_guard.png)

### 2. Internal Implementation & Verification
In `wmongo/wmongo/controller.py`, `has_permission(user_id, collection)` queries `self.db['roles'].find_one({'user_id': user_id})` and verifies `collection in user_role.get('collections', [])`. When `WMongo(..., read_only=True)` is initialized, `insert()`, `update()`, and `delete()` raise `PermissionError('Database is in read-only mode!')` before touching MongoDB, while `find()` stays available. Implementing `__enter__` and `__exit__` guarantees `self.close()` closes `self.client` cleanly.

```python
from wmongo import WMongo

with WMongo(database="mydb", read_only=True) as wm:
    allowed = wm.has_permission(user_id="u_123", collection="users")
    docs = wm.find("users", {"active": True}) if allowed else []
    try:
        wm.insert("users", {"name": "Blocked"})
    except PermissionError as err:
        assert "read-only" in str(err)
    # __exit__ automatically calls wm.close() -> client.close()
    assert isinstance(docs, list)
```

![Fernet Encryption, JWT HS256, RBAC & ForensicModel Surface](https://raw.githubusercontent.com/wisrovi/wmongo/main/marketing/assets/charts/03_fernet_jwt_rbac_forensic_schema.png)

### 3. Key Engineering Highlights (Verified Repo Facts)
1. **has_permission(user_id, collection) checks db['roles'].find_one({'user_id': user_id}) against collections[]**
2. **read_only=True raises PermissionError on insert(), update(), and delete() while allowing find()**
3. **Context manager (__enter__/__exit__) calls close() -> self.client.close() automatically on block exit**

> **Open Technical Question:** Do you enforce read-only database guards at the Python ODM/client layer or rely solely on MongoDB user roles?

---
*Install: `pip install wmongo` · Explore [wisrovi/wmongo](https://github.com/wisrovi/wmongo) · PyPI: [wmongo](https://pypi.org/project/wmongo/) · Wisrovi Suite: [wisrovi.dev](https://wisrovi.dev)*
