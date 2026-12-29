Las escrituras accidentales desde workers de analítica o lecturas no autorizadas son fallos clásicos en MongoDB. wmongo v1.1.0 integra `has_permission(user_id, collection)`, guardias `read_only=True` y limpieza `__enter__`/`__exit__` directamente en `WMongo`.

En `wmongo/wmongo/controller.py`, `has_permission(user_id, collection)` consulta `self.db['roles'].find_one({'user_id': user_id})` y verifica `collection in user_role.get('collections', [])`. Con `WMongo(..., read_only=True)`, `insert()`, `update()` y `delete()` lanzan `PermissionError('Database is in read-only mode!')` antes de tocar MongoDB, manteniendo `find()` operativo. Además, `__enter__` y `__exit__` garantizan el cierre limpio con `self.close()`.

Aplicar `read_only=True` en la capa `WMongo` (`insert`/`update`/`delete`) y mantener `has_permission()` como puerta booleana explícita permite fallar rápido con `PermissionError` sin duplicar lógica de consulta a `roles`.

▸ has_permission(user_id, collection) consulta db['roles'].find_one({'user_id': user_id}) y su lista collections[]
▸ read_only=True lanza PermissionError en insert(), update() y delete() manteniendo find() activo
▸ Context manager (__enter__/__exit__) invoca close() -> self.client.close() automáticamente al salir del bloque

Instala: pip install wmongo

Pruébalo y verifícalo en 10 segundos:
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

Desliza la guía técnica A6 de 7 diapositivas adjunta (companion_es.pdf) para ver el diagrama de arquitectura, ambos gráficos verificados y las referencias de Suite Wisrovi.

❓ ¿Aplicáis la protección de solo lectura en el wrapper Python o dependéis únicamente de los roles de usuario en MongoDB?

Autor: William Steve Rodriguez Villamizar (Wisrovi)
🔗 Repositorio GitHub, paquete PyPI, portal Suite Wisrovi y ORCID en el primer comentario y en la Diapositiva 7 del PDF adjunto.

#Python #MongoDB #RBAC #Seguridad #SuiteWisrovi
