---
title: "Collection RBAC, read_only Guards & Context Lifecycle in wmongo v1.1.0"
published: false
tags: python, mongodb, security, rbac
---

# Collection RBAC, read_only Guards & Context Lifecycle in wmongo v1.1.0

Accidental writes from analytics workers or unauthorized collection reads are classic MongoDB failure modes. wmongo v1.1.0 builds `has_permission(user_id, collection)`, `read_only=True` write guards, and `__enter__`/`__exit__` lifecycle cleanup directly into `WMongo`.

*By William Steve Rodriguez Villamizar (Wisrovi) · https://orcid.org/0009-0005-0710-1861 · Wisrovi Suite*

![RBAC has_permission(), read_only Write Guards & Context Manager](https://raw.githubusercontent.com/wisrovi/wmongo/main/marketing/assets/charts/04_rbac_permissions_readonly_guard.png)

## Architecture & Trade-off
In `wmongo/wmongo/controller.py`, `has_permission(user_id, collection)` queries `self.db['roles'].find_one({'user_id': user_id})` and verifies `collection in user_role.get('collections', [])`. When `WMongo(..., read_only=True)` is initialized, `insert()`, `update()`, and `delete()` raise `PermissionError('Database is in read-only mode!')` before touching MongoDB, while `find()` stays available. Implementing `__enter__` and `__exit__` guarantees `self.close()` closes `self.client` cleanly.

Enforcing `read_only=True` at the `WMongo` wrapper level (`insert`/`update`/`delete`) and keeping `has_permission()` as an explicit boolean gate lets callers fail fast with `PermissionError` without duplicating MongoDB role-lookup boilerplate.

![Fernet Encryption, JWT HS256, RBAC & ForensicModel Surface](https://raw.githubusercontent.com/wisrovi/wmongo/main/marketing/assets/charts/03_fernet_jwt_rbac_forensic_schema.png)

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

## Why This Architecture Matters
- **has_permission(user_id, collection) checks db['roles'].find_one({'user_id': user_id}) against collections[]**
- **read_only=True raises PermissionError on insert(), update(), and delete() while allowing find()**
- **Context manager (__enter__/__exit__) calls close() -> self.client.close() automatically on block exit**
- **Zero extra middleware needed: RBAC, read_only guard, and lifecycle cleanup live in WMongo**

**Install:** `pip install wmongo`

**Question for the community:** Do you enforce read-only database guards at the Python ODM/client layer or rely solely on MongoDB user roles?

- GitHub: https://github.com/wisrovi/wmongo
- PyPI: https://pypi.org/project/wmongo/
- Wisrovi Suite: https://wisrovi.dev
