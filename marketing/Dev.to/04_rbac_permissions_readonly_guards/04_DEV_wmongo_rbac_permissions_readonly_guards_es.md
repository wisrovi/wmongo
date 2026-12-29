---
title: "RBAC por Colección, Guardias read_only y Context Manager en wmongo v1.1.0"
published: false
tags: python, mongodb, security, spanish
---

# RBAC por Colección, Guardias read_only y Context Manager en wmongo v1.1.0

Las escrituras accidentales desde workers de analítica o lecturas no autorizadas son fallos clásicos en MongoDB. wmongo v1.1.0 integra `has_permission(user_id, collection)`, guardias `read_only=True` y limpieza `__enter__`/`__exit__` directamente en `WMongo`.

*Por William Steve Rodriguez Villamizar (Wisrovi) · https://orcid.org/0009-0005-0710-1861 · Suite Wisrovi*

![RBAC has_permission(), Guardias read_only y Context Manager](https://raw.githubusercontent.com/wisrovi/wmongo/main/marketing/assets/charts/04_rbac_permissions_readonly_guard.png)

## Arquitectura y Compromiso de Diseño
En `wmongo/wmongo/controller.py`, `has_permission(user_id, collection)` consulta `self.db['roles'].find_one({'user_id': user_id})` y verifica `collection in user_role.get('collections', [])`. Con `WMongo(..., read_only=True)`, `insert()`, `update()` y `delete()` lanzan `PermissionError('Database is in read-only mode!')` antes de tocar MongoDB, manteniendo `find()` operativo. Además, `__enter__` y `__exit__` garantizan el cierre limpio con `self.close()`.

Aplicar `read_only=True` en la capa `WMongo` (`insert`/`update`/`delete`) y mantener `has_permission()` como puerta booleana explícita permite fallar rápido con `PermissionError` sin duplicar lógica de consulta a `roles`.

![Cifrado Fernet, JWT HS256, RBAC y Superficie ForensicModel](https://raw.githubusercontent.com/wisrovi/wmongo/main/marketing/assets/charts/03_fernet_jwt_rbac_forensic_schema.png)

```python
from wmongo import WMongo

with WMongo(database="mydb", read_only=True) as wm:
    allowed = wm.has_permission(user_id="u_123", collection="users")
    docs = wm.find("users", {"active": True}) if allowed else []
    try:
        wm.insert("users", {"name": "Bloqueado"})
    except PermissionError as err:
        assert "read-only" in str(err)
    # __exit__ llama automáticamente a wm.close() -> client.close()
    assert isinstance(docs, list)
```

## Por qué esta arquitectura marca la diferencia
- **has_permission(user_id, collection) consulta db['roles'].find_one({'user_id': user_id}) y su lista collections[]**
- **read_only=True lanza PermissionError en insert(), update() y delete() manteniendo find() activo**
- **Context manager (__enter__/__exit__) invoca close() -> self.client.close() automáticamente al salir del bloque**
- **Sin middleware adicional: RBAC, guardia read_only y cierre de conexión viven dentro de WMongo**

**Instalación:** `pip install wmongo`

**Pregunta para la comunidad:** ¿Aplicáis la protección de solo lectura en el wrapper Python o dependéis únicamente de los roles de usuario en MongoDB?

- GitHub: https://github.com/wisrovi/wmongo
- PyPI: https://pypi.org/project/wmongo/
- Suite Wisrovi: https://wisrovi.dev
