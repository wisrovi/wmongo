Accidental writes from analytics workers or unauthorized collection reads are classic MongoDB failure modes. wmongo v1.1.0 builds `has_permission(user_id, collection)`, `read_only=True` write guards, and `__enter__`/`__exit__` lifecycle cleanup directly into `WMongo`.

In `wmongo/wmongo/controller.py`, `has_permission(user_id, collection)` queries `self.db['roles'].find_one({'user_id': user_id})` and verifies `collection in user_role.get('collections', [])`. When `WMongo(..., read_only=True)` is initialized, `insert()`, `update()`, and `delete()` raise `PermissionError('Database is in read-only mode!')` before touching MongoDB, while `find()` stays available. Implementing `__enter__` and `__exit__` guarantees `self.close()` closes `self.client` cleanly.

Enforcing `read_only=True` at the `WMongo` wrapper level (`insert`/`update`/`delete`) and keeping `has_permission()` as an explicit boolean gate lets callers fail fast with `PermissionError` without duplicating MongoDB role-lookup boilerplate.

▸ has_permission(user_id, collection) checks db['roles'].find_one({'user_id': user_id}) against collections[]
▸ read_only=True raises PermissionError on insert(), update(), and delete() while allowing find()
▸ Context manager (__enter__/__exit__) calls close() -> self.client.close() automatically on block exit

Install: pip install wmongo

Try & verify in 10 seconds:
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

Swipe through the attached 7-slide A6 engineering guide (companion_en.pdf) for the architecture diagram, both verified charts, and full Wisrovi Suite references.

❓ Do you enforce read-only database guards at the Python ODM/client layer or rely solely on MongoDB user roles?

Author: William Steve Rodriguez Villamizar (Wisrovi)
🔗 GitHub repo, PyPI package, Wisrovi Suite portal & ORCID in the first comment and Slide 7 of the attached PDF.

#Python #MongoDB #RBAC #Security #WisroviSuite
