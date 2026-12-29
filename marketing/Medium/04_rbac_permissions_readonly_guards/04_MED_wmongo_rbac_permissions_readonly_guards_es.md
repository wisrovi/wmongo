# RBAC por Colección, Guardias read_only y Context Manager en wmongo v1.1.0
## Inmersión Arquitectónica: Las escrituras accidentales desde workers de analítica o lecturas no autorizadas son fallos clásicos en MongoDB. wmongo v1.1.0 integra `has_permission(user_id, collection)`, guardias `read_only=True` y limpieza `__enter__`/`__exit__` directamente en `WMongo`.

*Por William Steve Rodriguez Villamizar (Wisrovi) · https://orcid.org/0009-0005-0710-1861 · Suite Wisrovi*

### 1. El Dilema Técnico
Los equipos suelen dispersar comprobaciones de roles y flags de solo lectura por dependencias FastAPI o scripts, dejando expuestas las rutas de escritura (`insert`, `update`, `delete`) cuando un servicio solo debe leer.

Aplicar `read_only=True` en la capa `WMongo` (`insert`/`update`/`delete`) y mantener `has_permission()` como puerta booleana explícita permite fallar rápido con `PermissionError` sin duplicar lógica de consulta a `roles`.

![RBAC has_permission(), Guardias read_only y Context Manager](https://raw.githubusercontent.com/wisrovi/wmongo/main/marketing/assets/charts/04_rbac_permissions_readonly_guard.png)

### 2. Implementación Interna y Verificación
En `wmongo/wmongo/controller.py`, `has_permission(user_id, collection)` consulta `self.db['roles'].find_one({'user_id': user_id})` y verifica `collection in user_role.get('collections', [])`. Con `WMongo(..., read_only=True)`, `insert()`, `update()` y `delete()` lanzan `PermissionError('Database is in read-only mode!')` antes de tocar MongoDB, manteniendo `find()` operativo. Además, `__enter__` y `__exit__` garantizan el cierre limpio con `self.close()`.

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

![Cifrado Fernet, JWT HS256, RBAC y Superficie ForensicModel](https://raw.githubusercontent.com/wisrovi/wmongo/main/marketing/assets/charts/03_fernet_jwt_rbac_forensic_schema.png)

### 3. Logros Clave de Ingeniería (Hechos Verificados del Repo)
1. **has_permission(user_id, collection) consulta db['roles'].find_one({'user_id': user_id}) y su lista collections[]**
2. **read_only=True lanza PermissionError en insert(), update() y delete() manteniendo find() activo**
3. **Context manager (__enter__/__exit__) invoca close() -> self.client.close() automáticamente al salir del bloque**

> **Pregunta Técnica Abierta:** ¿Aplicáis la protección de solo lectura en el wrapper Python o dependéis únicamente de los roles de usuario en MongoDB?

---
*Instala: `pip install wmongo` · Explora [wisrovi/wmongo](https://github.com/wisrovi/wmongo) · PyPI: [wmongo](https://pypi.org/project/wmongo/) · Suite Wisrovi: [wisrovi.dev](https://wisrovi.dev)*
