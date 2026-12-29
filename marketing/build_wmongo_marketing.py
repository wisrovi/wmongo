#!/usr/bin/env python3
"""Generate 5 real dark-theme matplotlib charts and 6-platform bilingual (EN/ES)
marketing assets for wmongo v1.1.0 (LinkedIn + A6 7-page PDFs with SVG diagrams,
Medium 3-section deep-dives, Dev.to drafts, Reddit [Showcase], X 4-tweet threads,
and Indie Hackers). Zero synthetic numbers; all metrics verified from repo files.
"""
import csv
import html as html_lib
import re
import subprocess
import tempfile
from datetime import date, timedelta
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
MKT = ROOT / "marketing"
CHARTS_DIR = MKT / "assets" / "charts"
CHROME = "/usr/bin/google-chrome"
AUTHOR_EN = "William Steve Rodriguez Villamizar (Wisrovi) · https://orcid.org/0009-0005-0710-1861"
AUTHOR_ES = "William Steve Rodriguez Villamizar (Wisrovi) · https://orcid.org/0009-0005-0710-1861"
REPO_URL = "https://github.com/wisrovi/wmongo"
PYPI_URL = "https://pypi.org/project/wmongo/"
ORCID_URL = "https://orcid.org/0009-0005-0710-1861"
SUITE_URL = "https://wisrovi.dev"

CHART_LABELS = {
    "01_pydantic_multi_table_nested_crud.png": (
        "5-Level Nested Pydantic Schema & Multi-Table Registry (wmongo v1.1.0)",
        "Esquema Pydantic Anidado en 5 Niveles y Registro Multi-Tabla (wmongo v1.1.0)",
    ),
    "02_async_motor_redis_notifications.png": (
        "WMongo Sync vs WMongoAsync (Motor) & Redis Pub/Sub Architecture",
        "WMongo Sync vs WMongoAsync (Motor) y Arquitectura Redis Pub/Sub",
    ),
    "03_fernet_jwt_rbac_forensic_schema.png": (
        "Fernet Encryption, JWT HS256, RBAC & ForensicModel Surface",
        "Cifrado Fernet, JWT HS256, RBAC y Superficie ForensicModel",
    ),
    "04_rbac_permissions_readonly_guard.png": (
        "RBAC has_permission(), read_only Write Guards & Context Manager",
        "RBAC has_permission(), Guardias read_only y Context Manager",
    ),
    "05_redis_ttl_cache_5level_nested_dto.png": (
        "Redis ex=300s Cache Keys & 5-Level Nested Pydantic DTO (17 Fields)",
        "Claves Caché Redis ex=300s y DTO Pydantic Anidado en 5 Niveles (17 Campos)",
    ),
}


def generate_charts() -> list[Path]:
    """Generate 5 dark-theme PNG charts strictly from verified repository facts."""
    CHARTS_DIR.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({
        "figure.facecolor": "#0b1120",
        "axes.facecolor": "#0f172a",
        "axes.edgecolor": "#334155",
        "axes.labelcolor": "#cbd5e1",
        "text.color": "#f8fafc",
        "xtick.color": "#94a3b8",
        "ytick.color": "#cbd5e1",
        "grid.color": "#1e293b",
        "font.family": "DejaVu Sans",
    })
    generated = []

    # --- Chart 1: 5-Level Nested Pydantic Schema & Repo Footprint ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.6), dpi=180)
    fig.suptitle(
        "wmongo v1.1.0 · 5-Level Nested Pydantic Schema & Multi-Table Registry (Verified Repo Facts)",
        fontsize=11.5, fontweight="bold", color="#38bdf8", y=0.97,
    )

    levels = [
        "Root: Company",
        "L1: Department",
        "L2: Manager",
        "L3: ContactInfo",
        "L4: Address",
        "L5: GeoCoordinates",
    ]
    fields_per_level = [2, 3, 3, 3, 4, 2]  # Verified from examples/wmongo_nested_crud/dto/company.py
    y_pos = np.arange(len(levels))
    bars1 = ax1.barh(y_pos, fields_per_level, color=["#38bdf8", "#0ea5e9", "#6366f1", "#8b5cf6", "#10b981", "#34d399"], height=0.58)
    ax1.set_yticks(y_pos)
    ax1.set_yticklabels(levels, fontsize=9)
    ax1.invert_yaxis()
    ax1.set_xlabel("Typed Pydantic Fields per Level (Total = 17)", fontsize=9)
    ax1.set_title("Nested DTO Depth (company.py)", fontsize=10, color="#e2e8f0", pad=8)
    ax1.set_xlim(0, 5.2)
    ax1.grid(axis="x", linestyle="--", alpha=0.5)
    for bar, val in zip(bars1, fields_per_level):
        ax1.text(val + 0.12, bar.get_y() + bar.get_height() / 2, f"{val} fields", va="center", fontsize=8.5, color="#f8fafc")

    repo_items = [
        "Example Suites\n(examples/)",
        "Example Scripts\n(*.py in examples/)",
        "Unit Tests\n(tests/*.py)",
        "Registry Accessors\n(app[M], app['m'], app.m)",
    ]
    repo_counts = [4, 14, 5, 3]
    bars2 = ax2.bar(np.arange(len(repo_items)), repo_counts, color=["#38bdf8", "#6366f1", "#10b981", "#f59e0b"], width=0.52)
    ax2.set_xticks(np.arange(len(repo_items)))
    ax2.set_xticklabels(repo_items, fontsize=8)
    ax2.set_ylabel("Verified Count", fontsize=9)
    ax2.set_title("Repository & Registry Footprint", fontsize=10, color="#e2e8f0", pad=8)
    ax2.set_ylim(0, 17)
    ax2.grid(axis="y", linestyle="--", alpha=0.5)
    for bar, val in zip(bars2, repo_counts):
        ax2.text(bar.get_x() + bar.get_width() / 2, val + 0.4, str(val), ha="center", fontsize=9, fontweight="bold", color="#f8fafc")

    fig.text(0.5, 0.015, "Source: pyproject.toml (v1.1.0), examples/wmongo_nested_crud/dto/company.py, tests/test_multi_table.py & test_ghost_audit.py", ha="center", fontsize=7.5, color="#94a3b8")
    plt.tight_layout(rect=[0, 0.04, 1, 0.92])
    p1 = CHARTS_DIR / "01_pydantic_multi_table_nested_crud.png"
    fig.savefig(p1, facecolor=fig.get_facecolor())
    plt.close(fig)
    generated.append(p1)

    # --- Chart 2: Sync vs Async Motor & Redis Notifications ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.6), dpi=180)
    fig.suptitle(
        "wmongo v1.1.0 · Sync (PyMongo) vs Async (Motor) & Redis Pub/Sub Surface",
        fontsize=11.5, fontweight="bold", color="#10b981", y=0.97,
    )

    cats = ["Public Methods\n(controller.py)", "Controller LOC\n(Lines of Code)", "Core Dependencies\n(requirements.txt)"]
    sync_vals = [10, 479, 11]
    async_vals = [6, 277, 11]
    # Plot two separate clean subplots: left = LOC & Methods normalized/annotated, right = Redis constants
    ax1.barh(["WMongo (PyMongo)\n479 LOC", "WMongoAsync (Motor)\n277 LOC"], [10, 6], color=["#38bdf8", "#10b981"], height=0.45)
    ax1.set_xlabel("Public Methods Count", fontsize=9)
    ax1.set_title("Sync vs Async Controller API Surface", fontsize=10, color="#e2e8f0", pad=8)
    ax1.set_xlim(0, 13)
    ax1.grid(axis="x", linestyle="--", alpha=0.5)
    ax1.text(10.2, 0, "10 methods (incl. RBAC & Fernet)", va="center", fontsize=8, color="#f8fafc")
    ax1.text(6.2, 1, "6 async CRUD/notify methods", va="center", fontsize=8, color="#f8fafc")

    redis_labels = [
        "Cache TTL\n(ex=300 s)",
        "Notified Actions\n(insert/update/delete)",
        "requirements.txt\nPackages",
        "Redis Queue\nChannel (1)",
    ]
    redis_vals = [300, 3, 11, 1]
    # Use log-free clean horizontal bar on right for non-TTL counts + callout box for 300s TTL & queue name
    r_labels = ["Notified CRUD Actions\n(insert, update, delete)", "requirements.txt\nDependencies", "Redis Queue Channels\n(wmongo:notifications:changes)"]
    r_vals = [3, 11, 1]
    bars_r = ax2.barh(np.arange(len(r_labels)), r_vals, color=["#f59e0b", "#6366f1", "#38bdf8"], height=0.48)
    ax2.set_yticks(np.arange(len(r_labels)))
    ax2.set_yticklabels(r_labels, fontsize=8.5)
    ax2.invert_yaxis()
    ax2.set_xlabel("Verified Count", fontsize=9)
    ax2.set_title("Redis Cache (300s TTL) & RedisQueueManager", fontsize=10, color="#e2e8f0", pad=8)
    ax2.set_xlim(0, 14)
    ax2.grid(axis="x", linestyle="--", alpha=0.5)
    for bar, val in zip(bars_r, r_vals):
        ax2.text(val + 0.3, bar.get_y() + bar.get_height() / 2, str(val), va="center", fontsize=9, fontweight="bold", color="#f8fafc")
    ax2.text(
        0.97, 0.12,
        "QUEUE_NAME = 'wmongo:notifications:changes'\nCache TTL = 300 s (insert & find)",
        transform=ax2.transAxes, ha="right", va="bottom", fontsize=7.8,
        bbox=dict(boxstyle="round,pad=0.4", facecolor="#020617", edgecolor="#334155"),
        color="#34d399",
    )

    fig.text(0.5, 0.015, "Source: wmongo/wmongo/controller.py (479 LOC), wmongo/wmongo_async/controller.py (277 LOC), requirements.txt", ha="center", fontsize=7.5, color="#94a3b8")
    plt.tight_layout(rect=[0, 0.04, 1, 0.92])
    p2 = CHARTS_DIR / "02_async_motor_redis_notifications.png"
    fig.savefig(p2, facecolor=fig.get_facecolor())
    plt.close(fig)
    generated.append(p2)

    # --- Chart 3: Fernet, JWT HS256, RBAC & ForensicModel Surface ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.6), dpi=180)
    fig.suptitle(
        "wmongo v1.1.0 · Security (Fernet + JWT HS256 + RBAC) & ForensicModel Schema",
        fontsize=11.5, fontweight="bold", color="#a5b4fc", y=0.97,
    )

    sec_labels = [
        "ForensicModel Fields\n(create/update/delete + status)",
        "test_ghost_audit.py\nUnit Tests",
        "TokenManager Methods\n(generate & verify HS256)",
        "Fernet Crypto Methods\n(encrypt & decrypt)",
        "Read-Only Guarded Ops\n(insert, update, delete)",
    ]
    sec_vals = [7, 3, 2, 2, 3]
    bars_s = ax1.barh(np.arange(len(sec_labels)), sec_vals, color=["#8b5cf6", "#10b981", "#38bdf8", "#f59e0b", "#ef4444"], height=0.55)
    ax1.set_yticks(np.arange(len(sec_labels)))
    ax1.set_yticklabels(sec_labels, fontsize=8.3)
    ax1.invert_yaxis()
    ax1.set_xlabel("Verified Component / Field Count", fontsize=9)
    ax1.set_title("Security & ForensicModel Surface (controller.py)", fontsize=10, color="#e2e8f0", pad=8)
    ax1.set_xlim(0, 9)
    ax1.grid(axis="x", linestyle="--", alpha=0.5)
    for bar, val in zip(bars_s, sec_vals):
        ax1.text(val + 0.2, bar.get_y() + bar.get_height() / 2, str(val), va="center", fontsize=9, fontweight="bold", color="#f8fafc")

    # Right panel: Structured component matrix (0 synthetic numbers)
    ax2.axis("off")
    ax2.set_title("Verified Security & Audit Contract", fontsize=10, color="#e2e8f0", pad=8)
    rows_txt = [
        ("Fernet Symmetric Crypto", "cryptography.fernet.Fernet · encrypt() / decrypt()", "#f59e0b"),
        ("JWT Authentication", "TokenManager · HS256 · default expires_in=3600 s", "#38bdf8"),
        ("Collection RBAC", "has_permission(user_id, collection) -> 'roles'", "#10b981"),
        ("Read-Only Protection", "read_only=True raises PermissionError on writes", "#ef4444"),
        ("ForensicModel & Flag", "Defined in controller.py (7 audit fields, forensic=bool)", "#a5b4fc"),
        ("Audit Implementation Note", "CRUD does NOT auto-write _forensic_audit_log yet", "#cbd5e1"),
    ]
    y_start = 0.86
    for title, desc, col in rows_txt:
        ax2.text(0.03, y_start, f"▪ {title}", fontsize=9, fontweight="bold", color=col, transform=ax2.transAxes)
        ax2.text(0.06, y_start - 0.055, desc, fontsize=8, color="#cbd5e1", transform=ax2.transAxes)
        y_start -= 0.145

    fig.text(0.5, 0.015, "Source: wmongo/wmongo/controller.py, wmongo/wmongo/jwt.py, tests/test_ghost_audit.py (5 total unit tests in tests/)", ha="center", fontsize=7.5, color="#94a3b8")
    plt.tight_layout(rect=[0, 0.04, 1, 0.92])
    p3 = CHARTS_DIR / "03_fernet_jwt_rbac_forensic_schema.png"
    fig.savefig(p3, facecolor=fig.get_facecolor())
    plt.close(fig)
    generated.append(p3)

    # --- Chart 4: RBAC has_permission(), read_only Write Guards & Context Manager ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.6), dpi=180)
    fig.suptitle(
        "wmongo v1.1.0 · Collection RBAC, read_only Write Guards & Context Manager Lifecycle",
        fontsize=11.5, fontweight="bold", color="#34d399", y=0.97,
    )

    guard_labels = [
        "read_only=True Guarded\nWrites (insert, update, delete)",
        "read_only=True Allowed\nReads (find)",
        "Context Manager Hooks\n(__enter__, __exit__ -> close)",
        "RBAC Lookup Collection\n(db['roles'].find_one)",
    ]
    guard_vals = [3, 1, 2, 1]
    bars4 = ax1.barh(
        np.arange(len(guard_labels)),
        guard_vals,
        color=["#ef4444", "#10b981", "#38bdf8", "#f59e0b"],
        height=0.52,
    )
    ax1.set_yticks(np.arange(len(guard_labels)))
    ax1.set_yticklabels(guard_labels, fontsize=8.4)
    ax1.invert_yaxis()
    ax1.set_xlabel("Verified Method / Collection Count", fontsize=9)
    ax1.set_title("WMongo Guard & Lifecycle Surface (controller.py)", fontsize=10, color="#e2e8f0", pad=8)
    ax1.set_xlim(0, 4.5)
    ax1.grid(axis="x", linestyle="--", alpha=0.5)
    for bar, val in zip(bars4, guard_vals):
        ax1.text(val + 0.12, bar.get_y() + bar.get_height() / 2, str(val), va="center", fontsize=9, fontweight="bold", color="#f8fafc")

    ax2.axis("off")
    ax2.set_title("Verified Runtime Contracts (Zero Synthetic Metrics)", fontsize=10, color="#e2e8f0", pad=8)
    rbac_rows = [
        ("has_permission(user_id, collection)", "Queries db['roles'].find_one({'user_id': user_id})", "#10b981"),
        ("Collection Allow-List Check", "Evaluates collection in user_role.get('collections', [])", "#38bdf8"),
        ("read_only=True Write Guard", "Raises PermissionError('Database is in read-only mode!')", "#ef4444"),
        ("Guarded Mutation Methods", "insert(), update(), and delete() check self.read_only", "#f59e0b"),
        ("Context Manager Cleanup", "__enter__() -> self; __exit__() -> self.close() -> client.close()", "#a5b4fc"),
    ]
    y_pos_r = 0.85
    for title, desc, col in rbac_rows:
        ax2.text(0.03, y_pos_r, f"▪ {title}", fontsize=9, fontweight="bold", color=col, transform=ax2.transAxes)
        ax2.text(0.06, y_pos_r - 0.058, desc, fontsize=8, color="#cbd5e1", transform=ax2.transAxes)
        y_pos_r -= 0.168

    fig.text(0.5, 0.015, "Source: wmongo/wmongo/controller.py (WMongo.insert, find, update, delete, has_permission, close, __enter__, __exit__)", ha="center", fontsize=7.5, color="#94a3b8")
    plt.tight_layout(rect=[0, 0.04, 1, 0.92])
    p4 = CHARTS_DIR / "04_rbac_permissions_readonly_guard.png"
    fig.savefig(p4, facecolor=fig.get_facecolor())
    plt.close(fig)
    generated.append(p4)

    # --- Chart 5: Redis ex=300s Cache Keys & 5-Level Nested Pydantic DTO ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.6), dpi=180)
    fig.suptitle(
        "wmongo v1.1.0 · Redis ex=300s Cache Key Patterns & 5-Level Nested Pydantic DTO",
        fontsize=11.5, fontweight="bold", color="#38bdf8", y=0.97,
    )

    dto_levels = [
        "Root: Company",
        "L1: Department",
        "L2: Manager",
        "L3: ContactInfo",
        "L4: Address",
        "L5: GeoCoordinates",
    ]
    dto_fields = [2, 3, 3, 3, 4, 2]
    y_dto = np.arange(len(dto_levels))
    bars5 = ax1.barh(y_dto, dto_fields, color=["#38bdf8", "#0ea5e9", "#6366f1", "#8b5cf6", "#10b981", "#34d399"], height=0.56)
    ax1.set_yticks(y_dto)
    ax1.set_yticklabels(dto_levels, fontsize=8.8)
    ax1.invert_yaxis()
    ax1.set_xlabel("Typed Fields per Level (17 Total in company.py)", fontsize=9)
    ax1.set_title("examples/wmongo_nested_crud/dto/company.py", fontsize=10, color="#e2e8f0", pad=8)
    ax1.set_xlim(0, 5.2)
    ax1.grid(axis="x", linestyle="--", alpha=0.5)
    for bar, val in zip(bars5, dto_fields):
        ax1.text(val + 0.12, bar.get_y() + bar.get_height() / 2, f"{val} fields", va="center", fontsize=8.5, color="#f8fafc")

    ax2.axis("off")
    ax2.set_title("Redis Cache Keys (ex=300s) & Nested CRUD Scripts", fontsize=10, color="#e2e8f0", pad=8)
    cache_rows = [
        ("Insert Cache Key (ex=300s)", "cache:{collection}:{inserted_id} (WMongo & WMongoAsync)", "#10b981"),
        ("Query Cache Key (ex=300s)", "cache:{collection}:{str(query)} on find() reads", "#38bdf8"),
        ("JSON Serialization", "json.dumps(document) / json.loads(cached_data)", "#a5b4fc"),
        ("Nested CRUD Examples (4)", "01_create, 02_read_by_nested_path, 03_update, 04_delete", "#f59e0b"),
        ("Nested Query Dot-Notation", "department.manager.contact.address.geo.lat", "#34d399"),
    ]
    y_pos_c = 0.85
    for title, desc, col in cache_rows:
        ax2.text(0.03, y_pos_c, f"▪ {title}", fontsize=9, fontweight="bold", color=col, transform=ax2.transAxes)
        ax2.text(0.06, y_pos_c - 0.058, desc, fontsize=7.9, color="#cbd5e1", transform=ax2.transAxes)
        y_pos_c -= 0.168

    fig.text(0.5, 0.015, "Source: wmongo/wmongo/controller.py, wmongo/wmongo_async/controller.py, examples/wmongo_nested_crud/dto/company.py", ha="center", fontsize=7.5, color="#94a3b8")
    plt.tight_layout(rect=[0, 0.04, 1, 0.92])
    p5 = CHARTS_DIR / "05_redis_ttl_cache_5level_nested_dto.png"
    fig.savefig(p5, facecolor=fig.get_facecolor())
    plt.close(fig)
    generated.append(p5)
    return generated


def x_weighted_len(text: str) -> int:
    """Compute Twitter/X weighted character count (URLs=23 chars, common emojis=2)."""
    url_re = re.compile(r"https?://\S+")
    urls = url_re.findall(text)
    stripped = url_re.sub("", text)
    weight = len(urls) * 23
    for ch in stripped:
        # Emoji / supplementary plane characters count as 2 in X weighted length
        if ord(ch) > 0xFFFF or ch in ("⭐", "✅", "⚡", "🔐", "🧵", "📦", "🌐", "📄", "🆔"):
            weight += 2
        else:
            weight += 1
    return weight


TOPICS = [
    {
        "nn": "01",
        "slug": "pydantic_multi_table_nested_crud",
        "title_en": "5-Level Nested Pydantic CRUD & Multi-Table Registry in wmongo v1.1.0",
        "title_es": "CRUD Pydantic Anidado en 5 Niveles y Registro Multi-Tabla en wmongo v1.1.0",
        "hook_en": "Managing multiple MongoDB collections with raw PyMongo dictionaries leads to scattered collection names and untyped nested payloads. wmongo v1.1.0 introduces a multi-table repository registry (`app[Model]`, `app['name']`, `app.name`) and validates 5-level nested Pydantic schemas.",
        "hook_es": "Gestionar múltiples colecciones MongoDB con diccionarios PyMongo crudos dispersa nombres de colección y rompe esquemas anidados. wmongo v1.1.0 aporta un registro multi-tabla (`app[Model]`, `app['name']`, `app.name`) y valida modelos Pydantic anidados en 5 niveles.",
        "dilemma_en": "Applications rarely use a single MongoDB collection. Teams end up passing raw collection strings across services while nested documents (Company -> Department -> Manager -> ContactInfo -> Address -> GeoCoordinates) lack typed validation before hitting MongoDB.",
        "dilemma_es": "Las aplicaciones rara vez usan una sola colección MongoDB. Los equipos acaban pasando cadenas sueltas entre servicios mientras los documentos profundos (Company -> Department -> Manager -> ContactInfo -> Address -> GeoCoordinates) llegan sin validación tipada.",
        "arch_en": "In `wmongo/wmongo/controller.py` (479 LOC), `WMongo(models=[...])` registers each Pydantic `BaseModel` via `register_model()` into `_repositories` and `_repositories_by_name`, enabling three uniform access patterns: `app[Model]`, `app['model']`, and `app.model`. The `examples/wmongo_nested_crud/` suite demonstrates 5-level nested CRUD across 6 Pydantic classes and 17 typed fields, backed by 5 unit tests in `tests/` (`test_multi_table.py` and `test_ghost_audit.py`).",
        "arch_es": "En `wmongo/wmongo/controller.py` (479 LOC), `WMongo(models=[...])` registra cada `BaseModel` de Pydantic mediante `register_model()` en `_repositories` y `_repositories_by_name`, habilitando tres accesos uniformes: `app[Model]`, `app['model']` y `app.model`. La suite `examples/wmongo_nested_crud/` demuestra CRUD anidado en 5 niveles con 6 clases Pydantic y 17 campos tipados, respaldado por 5 tests unitarios en `tests/` (`test_multi_table.py` y `test_ghost_audit.py`).",
        "tradeoff_en": "Why keep `WMongo` compatible with both single-model (`WMongo(model=User)`) and multi-table (`WMongo(models=[...])`) modes? Existing callers keep zero-breakage legacy behavior while new services gain centralized model-to-collection routing and context-manager cleanup (`with WMongo(...) as wm:`).",
        "tradeoff_es": "¿Por qué mantener `WMongo` compatible con modo mono-modelo (`WMongo(model=User)`) y multi-tabla (`WMongo(models=[...])`)? El código legado conserva compatibilidad total mientras los nuevos servicios ganan enrutamiento centralizado y cierre automático con context manager (`with WMongo(...) as wm:`).",
        "bullets_en": [
            "Multi-table registry in WMongo(models=[...]) with app[Model], app['name'], and app.name accessors",
            "5-level nested Pydantic example (Company -> Department -> Manager -> ContactInfo -> Address -> GeoCoordinates, 17 fields)",
            "4 example suites (14 Python scripts) + 5 pytest unit tests in tests/ (test_multi_table.py, test_ghost_audit.py)",
            "Zero-breakage single-model and multi-table initialization in wmongo v1.1.0 (pyproject.toml)",
        ],
        "bullets_es": [
            "Registro multi-tabla en WMongo(models=[...]) con accesos app[Model], app['name'] y app.name",
            "Ejemplo Pydantic en 5 niveles (Company -> Department -> Manager -> ContactInfo -> Address -> GeoCoordinates, 17 campos)",
            "4 suites de ejemplos (14 scripts Python) + 5 tests pytest en tests/ (test_multi_table.py, test_ghost_audit.py)",
            "Inicialización compatible mono-modelo y multi-tabla en wmongo v1.1.0 (pyproject.toml)",
        ],
        "snippet_12": (
            "from pydantic import BaseModel\n"
            "from wmongo import WMongo\n\n"
            "class User(BaseModel):\n"
            "    name: str\n"
            "    email: str\n\n"
            "class Product(BaseModel):\n"
            "    title: str\n"
            "    price: float\n\n"
            "app = WMongo(models=[User, Product], database=\"mydb\")\n"
            "assert app[User].table_name == \"user\"\n"
            "assert app[\"product\"].table_name == \"product\"\n"
            "assert app.user.table_name == \"user\""
        ),
        "snippet_12_es": (
            "from pydantic import BaseModel\n"
            "from wmongo import WMongo\n\n"
            "class User(BaseModel):\n"
            "    name: str\n"
            "    email: str\n\n"
            "class Product(BaseModel):\n"
            "    title: str\n"
            "    price: float\n\n"
            "app = WMongo(models=[User, Product], database=\"mydb\")\n"
            "assert app[User].table_name == \"user\"\n"
            "assert app[\"product\"].table_name == \"product\"\n"
            "assert app.user.table_name == \"user\""
        ),
        "sub1_en": "Multi-Table Registry · 5-Level Pydantic DTOs · wmongo v1.1.0",
        "sub1_es": "Registro Multi-Tabla · DTOs Pydantic 5 Niveles · wmongo v1.1.0",
        "svg_en": (
            '<svg viewBox="0 0 280 120" width="100%" style="background:#020617;border-radius:8px;border:1px solid #334155;">'
            '<rect x="10" y="14" width="115" height="38" rx="6" fill="#0f172a" stroke="#38bdf8" stroke-width="1.5"/>'
            '<text x="67" y="31" fill="#38bdf8" font-size="8" font-weight="bold" text-anchor="middle">WMongo(models=[...])</text>'
            '<text x="67" y="43" fill="#cbd5e1" font-size="6.8" text-anchor="middle">register_model() Registry</text>'
            '<line x1="125" y1="33" x2="152" y2="33" stroke="#10b981" stroke-width="2"/>'
            '<rect x="155" y="14" width="115" height="38" rx="6" fill="#0f172a" stroke="#10b981" stroke-width="1.5"/>'
            '<text x="212" y="31" fill="#10b981" font-size="8" font-weight="bold" text-anchor="middle">3 Accessors</text>'
            '<text x="212" y="43" fill="#cbd5e1" font-size="6.8" text-anchor="middle">app[M] · app["m"] · app.m</text>'
            '<rect x="16" y="68" width="248" height="38" rx="6" fill="#0f172a" stroke="#6366f1" stroke-width="1.5"/>'
            '<text x="140" y="85" fill="#a5b4fc" font-size="7.6" font-weight="bold" text-anchor="middle">5-Level Nested Pydantic DTO (17 Fields)</text>'
            '<text x="140" y="97" fill="#e2e8f0" font-size="6.1" text-anchor="middle">Company -&gt; Dept -&gt; Manager -&gt; ContactInfo -&gt; Address -&gt; Geo</text>'
            '</svg>'
        ),
        "svg_es": (
            '<svg viewBox="0 0 280 120" width="100%" style="background:#020617;border-radius:8px;border:1px solid #334155;">'
            '<rect x="10" y="14" width="115" height="38" rx="6" fill="#0f172a" stroke="#38bdf8" stroke-width="1.5"/>'
            '<text x="67" y="31" fill="#38bdf8" font-size="8" font-weight="bold" text-anchor="middle">WMongo(models=[...])</text>'
            '<text x="67" y="43" fill="#cbd5e1" font-size="6.8" text-anchor="middle">Registro register_model()</text>'
            '<line x1="125" y1="33" x2="152" y2="33" stroke="#10b981" stroke-width="2"/>'
            '<rect x="155" y="14" width="115" height="38" rx="6" fill="#0f172a" stroke="#10b981" stroke-width="1.5"/>'
            '<text x="212" y="31" fill="#10b981" font-size="8" font-weight="bold" text-anchor="middle">3 Accesos</text>'
            '<text x="212" y="43" fill="#cbd5e1" font-size="6.8" text-anchor="middle">app[M] · app["m"] · app.m</text>'
            '<rect x="16" y="68" width="248" height="38" rx="6" fill="#0f172a" stroke="#6366f1" stroke-width="1.5"/>'
            '<text x="140" y="85" fill="#a5b4fc" font-size="7.6" font-weight="bold" text-anchor="middle">DTO Pydantic 5 Niveles (17 Campos)</text>'
            '<text x="140" y="97" fill="#e2e8f0" font-size="6.1" text-anchor="middle">Company -&gt; Dept -&gt; Manager -&gt; ContactInfo -&gt; Address -&gt; Geo</text>'
            '</svg>'
        ),
        "x_t1_en": "🧵 1/4 Raw PyMongo dicts scatter collection strings across services. wmongo v1.1.0 adds a multi-table Pydantic registry: WMongo(models=[User, Product]) with app[User], app['user'], and app.user accessors.",
        "x_t1_es": "🧵 1/4 Los dicts crudos de PyMongo dispersan colecciones. wmongo v1.1.0 añade un registro multi-tabla Pydantic: WMongo(models=[User, Product]) con accesos app[User], app['user'] y app.user.",
        "x_t2_en": "2/4 Includes a 5-level nested Pydantic suite (Company->Department->Manager->ContactInfo->Address->GeoCoordinates, 17 fields), 4 example suites (14 scripts) & 5 pytest tests. Install: pip install wmongo",
        "x_t2_es": "2/4 Incluye suite Pydantic de 5 niveles (Company->Department->Manager->ContactInfo->Address->GeoCoordinates, 17 campos), 4 suites de ejemplos (14 scripts) y 5 tests pytest. Instala: pip install wmongo",
        "install_cmd": "pip install wmongo",
        "short_cmd": "pip install wmongo",
        "chart": "01_pydantic_multi_table_nested_crud.png",
        "chart2": "02_async_motor_redis_notifications.png",
        "tags_en": "python, mongodb, pydantic, opensource",
        "tags_es": "python, mongodb, opensource, spanish",
        "hashtags_en": "#Python #MongoDB #Pydantic #OpenSource #WisroviSuite",
        "hashtags_es": "#Python #MongoDB #Pydantic #OpenSource #SuiteWisrovi",
        "question_en": "How do you organize multi-collection Pydantic models in MongoDB services—centralized registries or per-collection DAO classes?",
        "question_es": "¿Cómo organizáis modelos Pydantic multi-colección en MongoDB: registros centralizados o clases DAO por colección?",
    },
    {
        "nn": "02",
        "slug": "async_motor_redis_notifications",
        "title_en": "Sync PyMongo + Async Motor & Real-Time Redis Pub/Sub in wmongo v1.1.0",
        "title_es": "PyMongo Sync + Motor Async y Notificaciones Redis Pub/Sub en wmongo v1.1.0",
        "hook_en": "Polling MongoDB for document mutations wastes connections and CPU. wmongo v1.1.0 unifies synchronous PyMongo (`WMongo`) and asynchronous Motor (`WMongoAsync`) with optional Redis caching (300s TTL) and `RedisQueueManager` Pub/Sub on `wmongo:notifications:changes`.",
        "hook_es": "Hacer polling a MongoDB para detectar cambios desperdicia conexiones y CPU. wmongo v1.1.0 unifica PyMongo síncrono (`WMongo`) y Motor asíncrono (`WMongoAsync`) con caché Redis opcional (TTL 300s) y Pub/Sub vía `RedisQueueManager` en `wmongo:notifications:changes`.",
        "dilemma_en": "Teams often maintain separate boilerplate for sync scripts, async FastAPI/Motor microservices, Redis read-through caching, and change notifications—leading to inconsistent cache keys and duplicated error handling.",
        "dilemma_es": "Los equipos suelen mantener código repetido para scripts síncronos, microservicios asíncronos Motor/FastAPI, caché Redis y notificaciones de cambio, duplicando claves y manejo de errores.",
        "arch_en": "`WMongo` (479 LOC) wraps `MongoClient` while `WMongoAsync` (277 LOC) wraps `AsyncIOMotorClient` with an identical CRUD surface (`insert`, `find`, `update`, `delete`). When `redis_host`, `redis_port`, and `redis_db` are supplied, both clients cache `insert` and `find` results in Redis with `ex=300` (300s TTL). Enabling `enable_notifications=True` publishes JSON mutation events (`insert`, `update`, `delete`) via `wredis.queue.RedisQueueManager` to `wmongo:notifications:changes`, consumed via `listen_notifications()`.",
        "arch_es": "`WMongo` (479 LOC) envuelve `MongoClient` y `WMongoAsync` (277 LOC) envuelve `AsyncIOMotorClient` con una interfaz CRUD equivalente (`insert`, `find`, `update`, `delete`). Si se configuran `redis_host`, `redis_port` y `redis_db`, ambos cachean `insert` y `find` en Redis con `ex=300` (TTL 300s). Con `enable_notifications=True`, publican eventos JSON (`insert`, `update`, `delete`) vía `wredis.queue.RedisQueueManager` en `wmongo:notifications:changes`, consumibles con `listen_notifications()`.",
        "tradeoff_en": "Why integrate `wredis.queue.RedisQueueManager` as an optional dependency? Services without Redis still run `WMongo` and `WMongoAsync` cleanly (falling back with a `loguru` warning if `wredis` is absent or Redis is unreachable), while event-driven microservices get instant mutation streams without MongoDB replica-set oplog setup.",
        "tradeoff_es": "¿Por qué integrar `wredis.queue.RedisQueueManager` como dependencia opcional? Los servicios sin Redis ejecutan `WMongo` y `WMongoAsync` sin fallos (con aviso `loguru` si falta `wredis` o Redis no responde), y los microservicios orientados a eventos obtienen streams inmediatos sin configurar replica-set oplog.",
        "bullets_en": [
            "Dual engine: WMongo (PyMongo, 479 LOC) + WMongoAsync (AsyncIOMotorClient, 277 LOC)",
            "Redis read/write cache with ex=300 (300s TTL) on insert() and find() operations",
            "Event-driven mutations via wredis.queue.RedisQueueManager on channel 'wmongo:notifications:changes'",
            "Graceful fallback when Redis or wredis is unavailable (non-blocking warning via loguru)",
        ],
        "bullets_es": [
            "Motor dual: WMongo (PyMongo, 479 LOC) + WMongoAsync (AsyncIOMotorClient, 277 LOC)",
            "Caché Redis con ex=300 (TTL 300s) en operaciones insert() y find()",
            "Mutaciones orientadas a eventos vía wredis.queue.RedisQueueManager en 'wmongo:notifications:changes'",
            "Degradación segura si Redis o wredis no están disponibles (aviso no bloqueante vía loguru)",
        ],
        "snippet_12": (
            "import asyncio\n"
            "from wmongo import WMongoAsync\n\n"
            "async def run_async_crud():\n"
            "    async with WMongoAsync(\n"
            "        database=\"mydb\",\n"
            "        enable_notifications=True,\n"
            "        redis_host=\"localhost\",\n"
            "        redis_port=6379,\n"
            "        redis_db=0,\n"
            "    ) as db:\n"
            "        doc_id = await db.insert(\"users\", {\"name\": \"Ada\", \"role\": \"ai\"})\n"
            "        rows = await db.find(\"users\", {\"name\": \"Ada\"})\n"
            "        return doc_id, len(rows)\n\n"
            "asyncio.run(run_async_crud())"
        ),
        "snippet_12_es": (
            "import asyncio\n"
            "from wmongo import WMongoAsync\n\n"
            "async def run_async_crud():\n"
            "    async with WMongoAsync(\n"
            "        database=\"mydb\",\n"
            "        enable_notifications=True,\n"
            "        redis_host=\"localhost\",\n"
            "        redis_port=6379,\n"
            "        redis_db=0,\n"
            "    ) as db:\n"
            "        doc_id = await db.insert(\"users\", {\"name\": \"Ada\", \"role\": \"ai\"})\n"
            "        rows = await db.find(\"users\", {\"name\": \"Ada\"})\n"
            "        return doc_id, len(rows)\n\n"
            "asyncio.run(run_async_crud())"
        ),
        "sub1_en": "PyMongo + Motor Async · Redis 300s Cache · wredis Pub/Sub",
        "sub1_es": "PyMongo + Motor Async · Caché Redis 300s · Pub/Sub wredis",
        "svg_en": (
            '<svg viewBox="0 0 280 120" width="100%" style="background:#020617;border-radius:8px;border:1px solid #334155;">'
            '<rect x="10" y="14" width="115" height="38" rx="6" fill="#0f172a" stroke="#38bdf8" stroke-width="1.5"/>'
            '<text x="67" y="31" fill="#38bdf8" font-size="7.8" font-weight="bold" text-anchor="middle">WMongo / WMongoAsync</text>'
            '<text x="67" y="43" fill="#cbd5e1" font-size="6.8" text-anchor="middle">PyMongo + Motor AsyncIO</text>'
            '<line x1="125" y1="33" x2="152" y2="33" stroke="#10b981" stroke-width="2"/>'
            '<rect x="155" y="14" width="115" height="38" rx="6" fill="#0f172a" stroke="#10b981" stroke-width="1.5"/>'
            '<text x="212" y="31" fill="#10b981" font-size="8" font-weight="bold" text-anchor="middle">Redis Cache</text>'
            '<text x="212" y="43" fill="#cbd5e1" font-size="6.8" text-anchor="middle">ex=300 s (insert &amp; find)</text>'
            '<rect x="16" y="68" width="248" height="38" rx="6" fill="#0f172a" stroke="#f59e0b" stroke-width="1.5"/>'
            '<text x="140" y="85" fill="#fbbf24" font-size="7.6" font-weight="bold" text-anchor="middle">wredis.queue.RedisQueueManager</text>'
            '<text x="140" y="97" fill="#e2e8f0" font-size="6.2" text-anchor="middle">wmongo:notifications:changes (insert / update / delete)</text>'
            '</svg>'
        ),
        "svg_es": (
            '<svg viewBox="0 0 280 120" width="100%" style="background:#020617;border-radius:8px;border:1px solid #334155;">'
            '<rect x="10" y="14" width="115" height="38" rx="6" fill="#0f172a" stroke="#38bdf8" stroke-width="1.5"/>'
            '<text x="67" y="31" fill="#38bdf8" font-size="7.8" font-weight="bold" text-anchor="middle">WMongo / WMongoAsync</text>'
            '<text x="67" y="43" fill="#cbd5e1" font-size="6.8" text-anchor="middle">PyMongo + Motor AsyncIO</text>'
            '<line x1="125" y1="33" x2="152" y2="33" stroke="#10b981" stroke-width="2"/>'
            '<rect x="155" y="14" width="115" height="38" rx="6" fill="#0f172a" stroke="#10b981" stroke-width="1.5"/>'
            '<text x="212" y="31" fill="#10b981" font-size="8" font-weight="bold" text-anchor="middle">Caché Redis</text>'
            '<text x="212" y="43" fill="#cbd5e1" font-size="6.8" text-anchor="middle">ex=300 s (insert y find)</text>'
            '<rect x="16" y="68" width="248" height="38" rx="6" fill="#0f172a" stroke="#f59e0b" stroke-width="1.5"/>'
            '<text x="140" y="85" fill="#fbbf24" font-size="7.6" font-weight="bold" text-anchor="middle">wredis.queue.RedisQueueManager</text>'
            '<text x="140" y="97" fill="#e2e8f0" font-size="6.2" text-anchor="middle">wmongo:notifications:changes (insert / update / delete)</text>'
            '</svg>'
        ),
        "x_t1_en": "🧵 1/4 Polling MongoDB for changes wastes connections. wmongo v1.1.0 pairs sync WMongo (PyMongo) & async WMongoAsync (Motor) with optional Redis caching (ex=300s) and RedisQueueManager Pub/Sub.",
        "x_t1_es": "🧵 1/4 Hacer polling a MongoDB desperdicia conexiones. wmongo v1.1.0 une WMongo (PyMongo) y WMongoAsync (Motor) con caché Redis opcional (ex=300s) y Pub/Sub vía RedisQueueManager.",
        "x_t2_en": "2/4 Every insert/update/delete emits JSON events to 'wmongo:notifications:changes' with graceful fallback if Redis/wredis is absent. Try: pip install wmongo",
        "x_t2_es": "2/4 Cada insert/update/delete emite eventos JSON a 'wmongo:notifications:changes' con degradación segura si falta Redis/wredis. Prueba: pip install wmongo",
        "install_cmd": "pip install wmongo",
        "short_cmd": "pip install wmongo",
        "chart": "02_async_motor_redis_notifications.png",
        "chart2": "01_pydantic_multi_table_nested_crud.png",
        "tags_en": "python, asyncio, mongodb, redis",
        "tags_es": "python, asyncio, mongodb, spanish",
        "hashtags_en": "#Python #Motor #Redis #MongoDB #WisroviSuite",
        "hashtags_es": "#Python #Motor #Redis #MongoDB #SuiteWisrovi",
        "question_en": "Do you prefer MongoDB Change Streams (requiring a replica set) or Redis Pub/Sub hooks at the data-access layer for microservice events?",
        "question_es": "¿Preferís Change Streams de MongoDB (que exigen replica set) o hooks Redis Pub/Sub en la capa de datos para eventos entre microservicios?",
    },
    {
        "nn": "03",
        "slug": "fernet_jwt_rbac_forensic_schema",
        "title_en": "Fernet Encryption, JWT HS256, RBAC & ForensicModel in wmongo v1.1.0",
        "title_es": "Cifrado Fernet, JWT HS256, RBAC y ForensicModel en wmongo v1.1.0",
        "hook_en": "Data-layer security often gets bolted on as scattered middleware. wmongo v1.1.0 ships built-in Fernet symmetric encryption, JWT HS256 `TokenManager`, collection-level RBAC (`has_permission`), `read_only` write guards, and `ForensicModel` audit schema support.",
        "hook_es": "La seguridad en la capa de datos suele añadirse tarde como middleware disperso. wmongo v1.1.0 incluye cifrado simétrico Fernet, `TokenManager` JWT HS256, RBAC por colección (`has_permission`), modo `read_only` y soporte de esquema `ForensicModel`.",
        "dilemma_en": "Microservices need consistent field encryption, token verification, read-only replicas, and standardized audit fields without every developer reimplementing cryptography, JWT decoding, and role lookups.",
        "dilemma_es": "Los microservicios necesitan cifrado de campos, verificación de tokens, protección de solo lectura y campos de auditoría estandarizados sin reimplementar criptografía ni consultas de roles en cada servicio.",
        "arch_en": "In `wmongo/wmongo/controller.py` and `jwt.py`, `WMongo` exposes `encrypt()`/`decrypt()` backed by `cryptography.fernet.Fernet`, `TokenManager.generate_token()`/`verify_token()` using PyJWT `HS256` (default `expires_in=3600`s), `has_permission(user_id, collection)` against the `roles` collection, and `read_only=True` raising `PermissionError` on `insert`/`update`/`delete`. `ForensicModel` defines 7 audit fields (`create_by`, `create_in`, `update_by`, `update_in`, `delete_by`, `delete_in`, `status`) and `forensic` flag propagation is verified in `tests/test_ghost_audit.py` (explicitly noting that CRUD methods do not auto-write `_forensic_audit_log` yet).",
        "arch_es": "En `wmongo/wmongo/controller.py` y `jwt.py`, `WMongo` expone `encrypt()`/`decrypt()` con `cryptography.fernet.Fernet`, `TokenManager.generate_token()`/`verify_token()` con PyJWT `HS256` (`expires_in=3600`s por defecto), `has_permission(user_id, collection)` sobre la colección `roles` y `read_only=True` lanzando `PermissionError` en `insert`/`update`/`delete`. `ForensicModel` define 7 campos de auditoría (`create_by`, `create_in`, `update_by`, `update_in`, `delete_by`, `delete_in`, `status`) y la propagación del flag `forensic` está verificada en `tests/test_ghost_audit.py` (aclarando que el CRUD aún no escribe `_forensic_audit_log` automáticamente).",
        "tradeoff_en": "Keeping `forensic=False` by default preserves 100% backward compatibility for plain `BaseModel` classes while subclasses of `ForensicModel` automatically set `repo.forensic = True` across single and multi-table registries.",
        "tradeoff_es": "Mantener `forensic=False` por defecto garantiza 100% de retrocompatibilidad para `BaseModel` estándar, mientras que las subclases de `ForensicModel` activan `repo.forensic = True` automáticamente en registros simples y multi-tabla.",
        "bullets_en": [
            "Built-in Fernet symmetric encrypt()/decrypt() + PyJWT HS256 TokenManager (expires_in=3600s)",
            "Collection-level RBAC via has_permission(user_id, collection) + read_only=True PermissionError guard",
            "ForensicModel (7 audit fields) & forensic flag auto-detection in controller.py (tested in test_ghost_audit.py)",
            "Transparent status: ForensicModel & forensic flag exist in controller.py (CRUD _forensic_audit_log write not yet wired)",
        ],
        "bullets_es": [
            "Cifrado simétrico Fernet encrypt()/decrypt() + TokenManager PyJWT HS256 (expires_in=3600s)",
            "RBAC por colección vía has_permission(user_id, collection) + protección read_only=True (PermissionError)",
            "ForensicModel (7 campos) y autodetección del flag forensic en controller.py (verificado en test_ghost_audit.py)",
            "Transparencia técnica: ForensicModel y el flag forensic existen en controller.py (escritura automática en _forensic_audit_log pendiente)",
        ],
        "snippet_12": (
            "from wmongo import ForensicModel, WMongo\n"
            "from wmongo.wmongo.controller import TokenManager\n\n"
            "class AuditUser(ForensicModel):\n"
            "    name: str\n"
            "    email: str\n\n"
            "repo = WMongo(model=AuditUser, read_only=True)\n"
            "assert repo.forensic is True\n"
            "token = TokenManager.generate_token(\"u_42\", \"admin\")\n"
            "claims = TokenManager.verify_token(token)\n"
            "cipher = repo.encrypt(\"sensitive@example.com\")\n"
            "plain = repo.decrypt(cipher)\n"
            "assert claims[\"role\"] == \"admin\" and plain == \"sensitive@example.com\""
        ),
        "snippet_12_es": (
            "from wmongo import ForensicModel, WMongo\n"
            "from wmongo.wmongo.controller import TokenManager\n\n"
            "class AuditUser(ForensicModel):\n"
            "    name: str\n"
            "    email: str\n\n"
            "repo = WMongo(model=AuditUser, read_only=True)\n"
            "assert repo.forensic is True\n"
            "token = TokenManager.generate_token(\"u_42\", \"admin\")\n"
            "claims = TokenManager.verify_token(token)\n"
            "cipher = repo.encrypt(\"sensitive@example.com\")\n"
            "plain = repo.decrypt(cipher)\n"
            "assert claims[\"role\"] == \"admin\" and plain == \"sensitive@example.com\""
        ),
        "sub1_en": "Fernet · JWT HS256 · RBAC · ForensicModel Schema",
        "sub1_es": "Fernet · JWT HS256 · RBAC · Esquema ForensicModel",
        "svg_en": (
            '<svg viewBox="0 0 280 120" width="100%" style="background:#020617;border-radius:8px;border:1px solid #334155;">'
            '<rect x="10" y="14" width="115" height="38" rx="6" fill="#0f172a" stroke="#f59e0b" stroke-width="1.5"/>'
            '<text x="67" y="31" fill="#fbbf24" font-size="8" font-weight="bold" text-anchor="middle">Fernet + JWT HS256</text>'
            '<text x="67" y="43" fill="#cbd5e1" font-size="6.8" text-anchor="middle">encrypt() + TokenManager</text>'
            '<line x1="125" y1="33" x2="152" y2="33" stroke="#10b981" stroke-width="2"/>'
            '<rect x="155" y="14" width="115" height="38" rx="6" fill="#0f172a" stroke="#10b981" stroke-width="1.5"/>'
            '<text x="212" y="31" fill="#10b981" font-size="8" font-weight="bold" text-anchor="middle">RBAC &amp; read_only</text>'
            '<text x="212" y="43" fill="#cbd5e1" font-size="6.8" text-anchor="middle">has_permission() + Guard</text>'
            '<rect x="16" y="68" width="248" height="38" rx="6" fill="#0f172a" stroke="#a5b4fc" stroke-width="1.5"/>'
            '<text x="140" y="85" fill="#a5b4fc" font-size="7.6" font-weight="bold" text-anchor="middle">ForensicModel (7 Audit Fields) &amp; forensic Flag</text>'
            '<text x="140" y="97" fill="#e2e8f0" font-size="6.1" text-anchor="middle">Flag verified in controller.py (CRUD audit log write pending)</text>'
            '</svg>'
        ),
        "svg_es": (
            '<svg viewBox="0 0 280 120" width="100%" style="background:#020617;border-radius:8px;border:1px solid #334155;">'
            '<rect x="10" y="14" width="115" height="38" rx="6" fill="#0f172a" stroke="#f59e0b" stroke-width="1.5"/>'
            '<text x="67" y="31" fill="#fbbf24" font-size="8" font-weight="bold" text-anchor="middle">Fernet + JWT HS256</text>'
            '<text x="67" y="43" fill="#cbd5e1" font-size="6.8" text-anchor="middle">encrypt() + TokenManager</text>'
            '<line x1="125" y1="33" x2="152" y2="33" stroke="#10b981" stroke-width="2"/>'
            '<rect x="155" y="14" width="115" height="38" rx="6" fill="#0f172a" stroke="#10b981" stroke-width="1.5"/>'
            '<text x="212" y="31" fill="#10b981" font-size="8" font-weight="bold" text-anchor="middle">RBAC y read_only</text>'
            '<text x="212" y="43" fill="#cbd5e1" font-size="6.8" text-anchor="middle">has_permission() + Guardia</text>'
            '<rect x="16" y="68" width="248" height="38" rx="6" fill="#0f172a" stroke="#a5b4fc" stroke-width="1.5"/>'
            '<text x="140" y="85" fill="#a5b4fc" font-size="7.6" font-weight="bold" text-anchor="middle">ForensicModel (7 Campos) y Flag forensic</text>'
            '<text x="140" y="97" fill="#e2e8f0" font-size="6.1" text-anchor="middle">Flag verificado en controller.py (escritura log de auditoría pendiente)</text>'
            '</svg>'
        ),
        "x_t1_en": "🧵 1/4 Security in Python MongoDB layers is often bolted on late. wmongo v1.1.0 ships Fernet encrypt()/decrypt(), PyJWT HS256 TokenManager, has_permission() RBAC, and read_only=True write guards.",
        "x_t1_es": "🧵 1/4 La seguridad en capas MongoDB suele añadirse tarde. wmongo v1.1.0 incluye Fernet encrypt()/decrypt(), TokenManager PyJWT HS256, RBAC has_permission() y protección read_only=True.",
        "x_t2_en": "2/4 ForensicModel (7 audit fields) auto-enables the forensic flag in controller.py (3 pytest checks pass; CRUD _forensic_audit_log auto-write is not yet wired). Try: pip install wmongo",
        "x_t2_es": "2/4 ForensicModel (7 campos) activa el flag forensic en controller.py (3 checks pytest pasan; escritura automática _forensic_audit_log aún pendiente). Prueba: pip install wmongo",
        "install_cmd": "pip install wmongo",
        "short_cmd": "pip install wmongo",
        "chart": "03_fernet_jwt_rbac_forensic_schema.png",
        "chart2": "01_pydantic_multi_table_nested_crud.png",
        "tags_en": "python, security, mongodb, jwt",
        "tags_es": "python, security, mongodb, spanish",
        "hashtags_en": "#Python #Security #MongoDB #JWT #WisroviSuite",
        "hashtags_es": "#Python #Seguridad #MongoDB #JWT #SuiteWisrovi",
        "question_en": "Do you enforce field-level encryption and collection RBAC inside your Python data-access wrapper or in an external API gateway?",
        "question_es": "¿Aplicáis el cifrado de campos y el RBAC por colección dentro del wrapper de datos Python o en un API gateway externo?",
    },
    {
        "nn": "04",
        "slug": "rbac_permissions_readonly_guards",
        "title_en": "Collection RBAC, read_only Guards & Context Lifecycle in wmongo v1.1.0",
        "title_es": "RBAC por Colección, Guardias read_only y Context Manager en wmongo v1.1.0",
        "hook_en": "Accidental writes from analytics workers or unauthorized collection reads are classic MongoDB failure modes. wmongo v1.1.0 builds `has_permission(user_id, collection)`, `read_only=True` write guards, and `__enter__`/`__exit__` lifecycle cleanup directly into `WMongo`.",
        "hook_es": "Las escrituras accidentales desde workers de analítica o lecturas no autorizadas son fallos clásicos en MongoDB. wmongo v1.1.0 integra `has_permission(user_id, collection)`, guardias `read_only=True` y limpieza `__enter__`/`__exit__` directamente en `WMongo`.",
        "dilemma_en": "Teams often scatter role checks and read-only flags across FastAPI dependencies or cron scripts, leaving write paths (`insert`, `update`, `delete`) exposed when a service only needs read access or lacks explicit collection permissions.",
        "dilemma_es": "Los equipos suelen dispersar comprobaciones de roles y flags de solo lectura por dependencias FastAPI o scripts, dejando expuestas las rutas de escritura (`insert`, `update`, `delete`) cuando un servicio solo debe leer.",
        "arch_en": "In `wmongo/wmongo/controller.py`, `has_permission(user_id, collection)` queries `self.db['roles'].find_one({'user_id': user_id})` and verifies `collection in user_role.get('collections', [])`. When `WMongo(..., read_only=True)` is initialized, `insert()`, `update()`, and `delete()` raise `PermissionError('Database is in read-only mode!')` before touching MongoDB, while `find()` stays available. Implementing `__enter__` and `__exit__` guarantees `self.close()` closes `self.client` cleanly.",
        "arch_es": "En `wmongo/wmongo/controller.py`, `has_permission(user_id, collection)` consulta `self.db['roles'].find_one({'user_id': user_id})` y verifica `collection in user_role.get('collections', [])`. Con `WMongo(..., read_only=True)`, `insert()`, `update()` y `delete()` lanzan `PermissionError('Database is in read-only mode!')` antes de tocar MongoDB, manteniendo `find()` operativo. Además, `__enter__` y `__exit__` garantizan el cierre limpio con `self.close()`.",
        "tradeoff_en": "Enforcing `read_only=True` at the `WMongo` wrapper level (`insert`/`update`/`delete`) and keeping `has_permission()` as an explicit boolean gate lets callers fail fast with `PermissionError` without duplicating MongoDB role-lookup boilerplate.",
        "tradeoff_es": "Aplicar `read_only=True` en la capa `WMongo` (`insert`/`update`/`delete`) y mantener `has_permission()` como puerta booleana explícita permite fallar rápido con `PermissionError` sin duplicar lógica de consulta a `roles`.",
        "bullets_en": [
            "has_permission(user_id, collection) checks db['roles'].find_one({'user_id': user_id}) against collections[]",
            "read_only=True raises PermissionError on insert(), update(), and delete() while allowing find()",
            "Context manager (__enter__/__exit__) calls close() -> self.client.close() automatically on block exit",
            "Zero extra middleware needed: RBAC, read_only guard, and lifecycle cleanup live in WMongo",
        ],
        "bullets_es": [
            "has_permission(user_id, collection) consulta db['roles'].find_one({'user_id': user_id}) y su lista collections[]",
            "read_only=True lanza PermissionError en insert(), update() y delete() manteniendo find() activo",
            "Context manager (__enter__/__exit__) invoca close() -> self.client.close() automáticamente al salir del bloque",
            "Sin middleware adicional: RBAC, guardia read_only y cierre de conexión viven dentro de WMongo",
        ],
        "snippet_12": (
            "from wmongo import WMongo\n\n"
            "with WMongo(database=\"mydb\", read_only=True) as wm:\n"
            "    allowed = wm.has_permission(user_id=\"u_123\", collection=\"users\")\n"
            "    docs = wm.find(\"users\", {\"active\": True}) if allowed else []\n"
            "    try:\n"
            "        wm.insert(\"users\", {\"name\": \"Blocked\"})\n"
            "    except PermissionError as err:\n"
            "        assert \"read-only\" in str(err)\n"
            "    # __exit__ automatically calls wm.close() -> client.close()\n"
            "    assert isinstance(docs, list)"
        ),
        "snippet_12_es": (
            "from wmongo import WMongo\n\n"
            "with WMongo(database=\"mydb\", read_only=True) as wm:\n"
            "    allowed = wm.has_permission(user_id=\"u_123\", collection=\"users\")\n"
            "    docs = wm.find(\"users\", {\"active\": True}) if allowed else []\n"
            "    try:\n"
            "        wm.insert(\"users\", {\"name\": \"Bloqueado\"})\n"
            "    except PermissionError as err:\n"
            "        assert \"read-only\" in str(err)\n"
            "    # __exit__ llama automáticamente a wm.close() -> client.close()\n"
            "    assert isinstance(docs, list)"
        ),
        "sub1_en": "Collection RBAC · read_only Write Guards · Context Manager",
        "sub1_es": "RBAC por Colección · Guardias read_only · Context Manager",
        "svg_en": (
            '<svg viewBox="0 0 280 120" width="100%" style="background:#020617;border-radius:8px;border:1px solid #334155;">'
            '<rect x="10" y="14" width="118" height="38" rx="6" fill="#0f172a" stroke="#10b981" stroke-width="1.5"/>'
            '<text x="69" y="31" fill="#10b981" font-size="7.6" font-weight="bold" text-anchor="middle">has_permission()</text>'
            '<text x="69" y="43" fill="#cbd5e1" font-size="6.4" text-anchor="middle">db["roles"] -&gt; collections[]</text>'
            '<line x1="128" y1="33" x2="152" y2="33" stroke="#ef4444" stroke-width="2"/>'
            '<rect x="152" y="14" width="118" height="38" rx="6" fill="#0f172a" stroke="#ef4444" stroke-width="1.5"/>'
            '<text x="211" y="31" fill="#f87171" font-size="7.6" font-weight="bold" text-anchor="middle">read_only=True</text>'
            '<text x="211" y="43" fill="#cbd5e1" font-size="6.4" text-anchor="middle">PermissionError on writes</text>'
            '<rect x="16" y="68" width="248" height="38" rx="6" fill="#0f172a" stroke="#38bdf8" stroke-width="1.5"/>'
            '<text x="140" y="85" fill="#38bdf8" font-size="7.6" font-weight="bold" text-anchor="middle">with WMongo(...) as wm: (__enter__ / __exit__)</text>'
            '<text x="140" y="97" fill="#e2e8f0" font-size="6.2" text-anchor="middle">insert / update / delete guarded · find() allowed · close() on exit</text>'
            '</svg>'
        ),
        "svg_es": (
            '<svg viewBox="0 0 280 120" width="100%" style="background:#020617;border-radius:8px;border:1px solid #334155;">'
            '<rect x="10" y="14" width="118" height="38" rx="6" fill="#0f172a" stroke="#10b981" stroke-width="1.5"/>'
            '<text x="69" y="31" fill="#10b981" font-size="7.6" font-weight="bold" text-anchor="middle">has_permission()</text>'
            '<text x="69" y="43" fill="#cbd5e1" font-size="6.4" text-anchor="middle">db["roles"] -&gt; collections[]</text>'
            '<line x1="128" y1="33" x2="152" y2="33" stroke="#ef4444" stroke-width="2"/>'
            '<rect x="152" y="14" width="118" height="38" rx="6" fill="#0f172a" stroke="#ef4444" stroke-width="1.5"/>'
            '<text x="211" y="31" fill="#f87171" font-size="7.6" font-weight="bold" text-anchor="middle">read_only=True</text>'
            '<text x="211" y="43" fill="#cbd5e1" font-size="6.4" text-anchor="middle">PermissionError en escritura</text>'
            '<rect x="16" y="68" width="248" height="38" rx="6" fill="#0f172a" stroke="#38bdf8" stroke-width="1.5"/>'
            '<text x="140" y="85" fill="#38bdf8" font-size="7.6" font-weight="bold" text-anchor="middle">with WMongo(...) as wm: (__enter__ / __exit__)</text>'
            '<text x="140" y="97" fill="#e2e8f0" font-size="6.2" text-anchor="middle">insert/update/delete protegidos · find() activo · close() al salir</text>'
            '</svg>'
        ),
        "x_t1_en": "🧵 1/4 Accidental writes from read-only workers break production MongoDB collections. wmongo v1.1.0 builds has_permission(user_id, collection) RBAC & read_only=True guards right into WMongo.",
        "x_t1_es": "🧵 1/4 Las escrituras accidentales desde workers de solo lectura rompen colecciones MongoDB. wmongo v1.1.0 integra RBAC has_permission(user_id, collection) y guardias read_only=True en WMongo.",
        "x_t2_en": "2/4 read_only=True raises PermissionError on insert/update/delete while find() stays active, and __enter__/__exit__ runs close() automatically. Install: pip install wmongo",
        "x_t2_es": "2/4 read_only=True lanza PermissionError en insert/update/delete manteniendo find(), y __enter__/__exit__ ejecuta close() al salir. Instala: pip install wmongo",
        "install_cmd": "pip install wmongo",
        "short_cmd": "pip install wmongo",
        "chart": "04_rbac_permissions_readonly_guard.png",
        "chart2": "03_fernet_jwt_rbac_forensic_schema.png",
        "tags_en": "python, mongodb, security, rbac",
        "tags_es": "python, mongodb, security, spanish",
        "hashtags_en": "#Python #MongoDB #RBAC #Security #WisroviSuite",
        "hashtags_es": "#Python #MongoDB #RBAC #Seguridad #SuiteWisrovi",
        "question_en": "Do you enforce read-only database guards at the Python ODM/client layer or rely solely on MongoDB user roles?",
        "question_es": "¿Aplicáis la protección de solo lectura en el wrapper Python o dependéis únicamente de los roles de usuario en MongoDB?",
    },
    {
        "nn": "05",
        "slug": "redis_ttl_cache_5level_nested_dto",
        "title_en": "Redis ex=300s Cache Keys & 5-Level Nested Pydantic DTOs in wmongo v1.1.0",
        "title_es": "Claves Caché Redis ex=300s y DTOs Pydantic en 5 Niveles en wmongo v1.1.0",
        "hook_en": "Deeply nested MongoDB documents and repeated `find()` queries need both strict schema validation and predictable cache keys. wmongo v1.1.0 pairs `ex=300`s Redis key patterns (`cache:{collection}:{id}` and `cache:{collection}:{query}`) with a 5-level nested Pydantic DTO (`Company` -> `GeoCoordinates`, 17 fields).",
        "hook_es": "Los documentos MongoDB profundamente anidados y las consultas `find()` repetidas exigen validación estricta y claves de caché predecibles. wmongo v1.1.0 combina claves Redis `ex=300`s (`cache:{collection}:{id}` y `cache:{collection}:{query}`) con un DTO Pydantic de 5 niveles (`Company` -> `GeoCoordinates`, 17 campos).",
        "dilemma_en": "Nested documents (`Company -> Department -> Manager -> ContactInfo -> Address -> GeoCoordinates`) easily drift into untyped dicts, while ad-hoc Redis caching creates inconsistent key formats and stale entries without explicit TTLs.",
        "dilemma_es": "Los documentos anidados (`Company -> Department -> Manager -> ContactInfo -> Address -> GeoCoordinates`) derivan en diccionarios sin tipos, mientras una caché Redis improvisada genera claves inconsistentes sin TTL definido.",
        "arch_en": "Both `WMongo` and `WMongoAsync` serialize payloads with `json.dumps()` and store them in Redis with `ex=300` (300s TTL) under `cache:{collection}:{inserted_id}` on `insert()` and `cache:{collection}:{str(query)}` on `find()`. Meanwhile, `examples/wmongo_nested_crud/dto/company.py` models 6 Pydantic classes across 5 nested levels (17 typed fields total), exercised across 4 CRUD scripts (`01_create.py` to `04_delete_by_nested_query.py`) using dot-notation queries like `department.manager.contact.address.geo.lat`.",
        "arch_es": "Tanto `WMongo` como `WMongoAsync` serializan con `json.dumps()` y guardan en Redis con `ex=300` (TTL 300s) bajo `cache:{collection}:{inserted_id}` en `insert()` y `cache:{collection}:{str(query)}` en `find()`. A su vez, `examples/wmongo_nested_crud/dto/company.py` modela 6 clases Pydantic en 5 niveles (17 campos tipados), probadas en 4 scripts CRUD (`01_create.py` a `04_delete_by_nested_query.py`) con consultas dot-notation como `department.manager.contact.address.geo.lat`.",
        "tradeoff_en": "Using deterministic `cache:{collection}:{id}` and `cache:{collection}:{query}` keys with `ex=300` keeps Redis caching opt-in and transparent (`use_cache=True` only when `redis_host`, `redis_port`, `redis_db` pass `ping()`), while `model_dump()` hands MongoDB clean validated dictionaries.",
        "tradeoff_es": "Usar claves deterministas `cache:{collection}:{id}` y `cache:{collection}:{query}` con `ex=300` mantiene la caché Redis opcional y transparente (`use_cache=True` solo si `ping()` responde), mientras `model_dump()` entrega diccionarios validados a MongoDB.",
        "bullets_en": [
            "Deterministic Redis keys with ex=300s TTL: cache:{collection}:{id} on insert() and cache:{collection}:{query} on find()",
            "5-level nested Pydantic DTO (Company->Department->Manager->ContactInfo->Address->GeoCoordinates, 17 fields)",
            "4 end-to-end scripts in examples/wmongo_nested_crud/ supporting MongoDB dot-notation path queries",
            "Identical Redis caching contract across sync WMongo (PyMongo) and async WMongoAsync (Motor)",
        ],
        "bullets_es": [
            "Claves Redis deterministas con TTL ex=300s: cache:{collection}:{id} en insert() y cache:{collection}:{query} en find()",
            "DTO Pydantic de 5 niveles (Company->Department->Manager->ContactInfo->Address->GeoCoordinates, 17 campos)",
            "4 scripts completos en examples/wmongo_nested_crud/ con consultas MongoDB por ruta dot-notation",
            "Contrato de caché Redis idéntico entre WMongo síncrono (PyMongo) y WMongoAsync asíncrono (Motor)",
        ],
        "snippet_12": (
            "from examples.wmongo_nested_crud.dto import (\n"
            "    Address, Company, ContactInfo, Department, GeoCoordinates, Manager\n"
            ")\n"
            "from wmongo import WMongo\n\n"
            "company = Company(\n"
            "    company_name=\"TechCorp\", department=Department(\n"
            "        name=\"AI\", budget=5e6, manager=Manager(\n"
            "            name=\"Dr. Connor\", title=\"VP\", contact=ContactInfo(\n"
            "                email=\"ai@techcorp.com\", phone=\"+1-555-0199\",\n"
            "                address=Address(street=\"100 Way\", city=\"SF\", country=\"USA\",\n"
            "                                geo=GeoCoordinates(lat=37.7749, lon=-122.4194))))))\n"
            "with WMongo(database=\"mydb\", redis_host=\"localhost\", redis_port=6379, redis_db=0) as wm:\n"
            "    wm.insert(\"companies\", company.model_dump())  # cache:companies:<id> ex=300\n"
            "    hits = wm.find(\"companies\", {\"department.manager.contact.address.city\": \"SF\"})"
        ),
        "snippet_12_es": (
            "from examples.wmongo_nested_crud.dto import (\n"
            "    Address, Company, ContactInfo, Department, GeoCoordinates, Manager\n"
            ")\n"
            "from wmongo import WMongo\n\n"
            "company = Company(\n"
            "    company_name=\"TechCorp\", department=Department(\n"
            "        name=\"IA\", budget=5e6, manager=Manager(\n"
            "            name=\"Dra. Connor\", title=\"VP\", contact=ContactInfo(\n"
            "                email=\"ia@techcorp.com\", phone=\"+1-555-0199\",\n"
            "                address=Address(street=\"100 Way\", city=\"SF\", country=\"USA\",\n"
            "                                geo=GeoCoordinates(lat=37.7749, lon=-122.4194))))))\n"
            "with WMongo(database=\"mydb\", redis_host=\"localhost\", redis_port=6379, redis_db=0) as wm:\n"
            "    wm.insert(\"companies\", company.model_dump())  # cache:companies:<id> ex=300\n"
            "    hits = wm.find(\"companies\", {\"department.manager.contact.address.city\": \"SF\"})"
        ),
        "sub1_en": "Redis ex=300s Cache Keys · 5-Level Nested Pydantic DTO",
        "sub1_es": "Claves Caché Redis ex=300s · DTO Pydantic 5 Niveles",
        "svg_en": (
            '<svg viewBox="0 0 280 120" width="100%" style="background:#020617;border-radius:8px;border:1px solid #334155;">'
            '<rect x="10" y="14" width="122" height="38" rx="6" fill="#0f172a" stroke="#38bdf8" stroke-width="1.5"/>'
            '<text x="71" y="31" fill="#38bdf8" font-size="7.4" font-weight="bold" text-anchor="middle">5-Level Pydantic DTO</text>'
            '<text x="71" y="43" fill="#cbd5e1" font-size="6.2" text-anchor="middle">6 classes · 17 typed fields</text>'
            '<line x1="132" y1="33" x2="150" y2="33" stroke="#10b981" stroke-width="2"/>'
            '<rect x="150" y="14" width="120" height="38" rx="6" fill="#0f172a" stroke="#10b981" stroke-width="1.5"/>'
            '<text x="210" y="31" fill="#10b981" font-size="7.4" font-weight="bold" text-anchor="middle">Redis Cache (ex=300s)</text>'
            '<text x="210" y="43" fill="#cbd5e1" font-size="6.0" text-anchor="middle">cache:{col}:{id} &amp; {query}</text>'
            '<rect x="16" y="68" width="248" height="38" rx="6" fill="#0f172a" stroke="#6366f1" stroke-width="1.5"/>'
            '<text x="140" y="85" fill="#a5b4fc" font-size="7.3" font-weight="bold" text-anchor="middle">Company-&gt;Department-&gt;Manager-&gt;ContactInfo-&gt;Address-&gt;Geo</text>'
            '<text x="140" y="97" fill="#e2e8f0" font-size="6.1" text-anchor="middle">Dot-notation queries + identical WMongo / WMongoAsync cache</text>'
            '</svg>'
        ),
        "svg_es": (
            '<svg viewBox="0 0 280 120" width="100%" style="background:#020617;border-radius:8px;border:1px solid #334155;">'
            '<rect x="10" y="14" width="122" height="38" rx="6" fill="#0f172a" stroke="#38bdf8" stroke-width="1.5"/>'
            '<text x="71" y="31" fill="#38bdf8" font-size="7.4" font-weight="bold" text-anchor="middle">DTO Pydantic 5 Niveles</text>'
            '<text x="71" y="43" fill="#cbd5e1" font-size="6.2" text-anchor="middle">6 clases · 17 campos tipados</text>'
            '<line x1="132" y1="33" x2="150" y2="33" stroke="#10b981" stroke-width="2"/>'
            '<rect x="150" y="14" width="120" height="38" rx="6" fill="#0f172a" stroke="#10b981" stroke-width="1.5"/>'
            '<text x="210" y="31" fill="#10b981" font-size="7.4" font-weight="bold" text-anchor="middle">Caché Redis (ex=300s)</text>'
            '<text x="210" y="43" fill="#cbd5e1" font-size="6.0" text-anchor="middle">cache:{col}:{id} y {query}</text>'
            '<rect x="16" y="68" width="248" height="38" rx="6" fill="#0f172a" stroke="#6366f1" stroke-width="1.5"/>'
            '<text x="140" y="85" fill="#a5b4fc" font-size="7.3" font-weight="bold" text-anchor="middle">Company-&gt;Department-&gt;Manager-&gt;ContactInfo-&gt;Address-&gt;Geo</text>'
            '<text x="140" y="97" fill="#e2e8f0" font-size="6.1" text-anchor="middle">Consultas dot-notation + caché idéntica en WMongo y WMongoAsync</text>'
            '</svg>'
        ),
        "x_t1_en": "🧵 1/4 Deep MongoDB documents + repeated find() queries need typed validation & predictable caching. wmongo v1.1.0 pairs ex=300s Redis keys with a 5-level nested Pydantic DTO (17 fields).",
        "x_t1_es": "🧵 1/4 Los documentos MongoDB profundos y find() repetidos piden validación tipada y caché predecible. wmongo v1.1.0 une claves Redis ex=300s con un DTO Pydantic de 5 niveles (17 campos).",
        "x_t2_en": "2/4 WMongo & WMongoAsync cache under cache:{collection}:{id} & cache:{collection}:{query} (ex=300s), validated on Company->Department->Manager->ContactInfo->Address->Geo. pip install wmongo",
        "x_t2_es": "2/4 WMongo y WMongoAsync cachean bajo cache:{collection}:{id} y cache:{collection}:{query} (ex=300s), validado en Company->Department->Manager->ContactInfo->Address->Geo. pip install wmongo",
        "install_cmd": "pip install wmongo",
        "short_cmd": "pip install wmongo",
        "chart": "05_redis_ttl_cache_5level_nested_dto.png",
        "chart2": "02_async_motor_redis_notifications.png",
        "tags_en": "python, mongodb, pydantic, redis",
        "tags_es": "python, mongodb, pydantic, spanish",
        "hashtags_en": "#Python #MongoDB #Pydantic #Redis #WisroviSuite",
        "hashtags_es": "#Python #MongoDB #Pydantic #Redis #SuiteWisrovi",
        "question_en": "How do you key your Redis read-through cache for nested MongoDB queries—by serialized filter string or hashed query signatures?",
        "question_es": "¿Cómo estructuráis las claves de caché Redis para consultas MongoDB anidadas: por filtro serializado o firma hash de la consulta?",
    },
]


def render_a6_pdf(topic: dict, lang: str, out_pdf: Path) -> None:
    """Render a 7-page A6 PDF slide deck with clickable /URI links via headless Chrome."""
    title = topic[f"title_{lang}"]
    prob = re.sub(r"`([^`]+)`", r"<code>\1</code>", html_lib.escape(topic[f"dilemma_{lang}"]))
    bullets = topic[f"bullets_{lang}"]
    tradeoff = re.sub(r"`([^`]+)`", r"<code>\1</code>", topic[f"tradeoff_{lang}"])
    question = topic[f"question_{lang}"]
    snippet = topic["snippet_12"] if lang == "en" else topic["snippet_12_es"]
    chart_uri = (CHARTS_DIR / topic["chart"]).resolve().as_uri()
    chart2_uri = (CHARTS_DIR / topic["chart2"]).resolve().as_uri()

    if lang == "en":
        sub1 = topic["sub1_en"]
        f2 = "Verified architecture analysis · Wisrovi Suite"
        s3_title = "03 · Verified Architecture Flow"
        s3_body = (
            topic["svg_en"]
            + f'<ul style="font-size:8pt;padding-left:14px;margin:8px 0 0;color:#cbd5e1;line-height:1.35;"><li>{bullets[0]}</li><li>{bullets[2]}</li></ul>'
        )
        f3 = "wmongo v1.1.0 Python & MongoDB · Wisrovi Suite"
        s4_title = "04 · Try It in 10 Seconds"
        f4 = "Copy, run, and verify against your MongoDB instance"
        s5_title = "05 · Verified Repo Metrics"
        s6_title = "06 · Production Contract"
        s6_body = (
            f'<ul style="font-size:8.3pt;padding-left:14px;margin:0;color:#e2e8f0;line-height:1.4;">'
            f'<li>{bullets[1]}</li><li>{bullets[3]}</li>'
            f'<li>Zero synthetic numbers (verified from pyproject.toml, controller.py &amp; tests/)</li></ul>'
        )
        f6 = question
        s7_title = "07 · Install, Inspect & Explore Wisrovi Suite"
        s7_body = (
            f'<div style="font-size:7.6pt;line-height:1.42;">'
            f'<b>Install:</b><br/><code>{topic["install_cmd"]}</code><br/><br/>'
            f'<b>GitHub:</b> <a href="{REPO_URL}" style="color:#38bdf8;">{REPO_URL}</a><br/>'
            f'<b>PyPI:</b> <a href="{PYPI_URL}" style="color:#38bdf8;">{PYPI_URL}</a><br/>'
            f'<b>ORCID:</b> <a href="{ORCID_URL}" style="color:#38bdf8;">{ORCID_URL}</a><br/>'
            f'<b>Suite:</b> Wisrovi Suite (<a href="{SUITE_URL}" style="color:#38bdf8;">{SUITE_URL}</a>)'
            f'</div>'
        )
        f7 = f'Repo: <a href="{REPO_URL}" style="color:#38bdf8;">{REPO_URL}</a> · <a href="{SUITE_URL}" style="color:#38bdf8;">{SUITE_URL}</a>'
    else:
        sub1 = topic["sub1_es"]
        f2 = "Análisis de arquitectura verificada · Suite Wisrovi"
        s3_title = "03 · Flujo de Arquitectura Verificada"
        s3_body = (
            topic["svg_es"]
            + f'<ul style="font-size:8pt;padding-left:14px;margin:8px 0 0;color:#cbd5e1;line-height:1.35;"><li>{bullets[0]}</li><li>{bullets[2]}</li></ul>'
        )
        f3 = "wmongo v1.1.0 Python y MongoDB · Suite Wisrovi"
        s4_title = "04 · Pruébalo en 10 Segundos"
        f4 = "Copia, ejecuta y verifica con tu instancia MongoDB"
        s5_title = "05 · Métricas Verificadas del Repo"
        s6_title = "06 · Contrato de Producción"
        s6_body = (
            f'<ul style="font-size:8.3pt;padding-left:14px;margin:0;color:#e2e8f0;line-height:1.4;">'
            f'<li>{bullets[1]}</li><li>{bullets[3]}</li>'
            f'<li>Cero datos sintéticos (verificado en pyproject.toml, controller.py y tests/)</li></ul>'
        )
        f6 = question
        s7_title = "07 · Instala, Inspecciona y Explora Suite Wisrovi"
        s7_body = (
            f'<div style="font-size:7.6pt;line-height:1.42;">'
            f'<b>Instalación:</b><br/><code>{topic["install_cmd"]}</code><br/><br/>'
            f'<b>GitHub:</b> <a href="{REPO_URL}" style="color:#38bdf8;">{REPO_URL}</a><br/>'
            f'<b>PyPI:</b> <a href="{PYPI_URL}" style="color:#38bdf8;">{PYPI_URL}</a><br/>'
            f'<b>ORCID:</b> <a href="{ORCID_URL}" style="color:#38bdf8;">{ORCID_URL}</a><br/>'
            f'<b>Ecosistema:</b> Suite Wisrovi (<a href="{SUITE_URL}" style="color:#38bdf8;">{SUITE_URL}</a>)'
            f'</div>'
        )
        f7 = f'Repo: <a href="{REPO_URL}" style="color:#38bdf8;">{REPO_URL}</a> · <a href="{SUITE_URL}" style="color:#38bdf8;">{SUITE_URL}</a>'

    s5_charts = (
        f'<div style="display:flex;gap:4px;align-items:center;">'
        f'<img src="{chart_uri}" style="width:49%;height:34mm;object-fit:contain;border-radius:4px;border:1px solid #334155;background:#020617;"/>'
        f'<img src="{chart2_uri}" style="width:49%;height:34mm;object-fit:contain;border-radius:4px;border:1px solid #334155;background:#020617;"/>'
        f'</div><p style="font-size:7.2pt;color:#cbd5e1;margin:6px 0 0;line-height:1.3;">{tradeoff}</p>'
    )

    slides = [
        (f"wmongo · {topic['nn']}", f"{title}<br/><span style='font-size:9pt;color:#38bdf8;font-weight:500;'>{sub1}</span>", AUTHOR_EN if lang == "en" else AUTHOR_ES),
        ("02 · The Bottleneck" if lang == "en" else "02 · El Problema", f"<span style='font-size:9.8pt;line-height:1.38;'>{prob}</span>", f2),
        (s3_title, s3_body, f3),
        (s4_title, f"<pre>{html_lib.escape(snippet)}</pre>", f4),
        (s5_title, s5_charts, bullets[0]),
        (s6_title, s6_body, f6),
        (s7_title, s7_body, f7),
    ]
    slide_html = "\n".join(
        f'<div class="slide"><div class="tag">{h}</div><div class="mid">{body}</div><p class="foot">{ft}</p></div>'
        for h, body, ft in slides
    )
    html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
    @page {{ size: 105mm 148mm; margin: 0; }}
    body {{ margin: 0; font-family: system-ui, -apple-system, sans-serif; background: #0b1120; color: #f8fafc; }}
    .slide {{ width: 105mm; height: 148mm; box-sizing: border-box; padding: 9mm 8mm; page-break-after: always; display: flex; flex-direction: column; justify-content: space-between; background: linear-gradient(155deg, #0b1120 0%, #131c33 100%); border-left: 3px solid #38bdf8; }}
    .tag {{ font-size: 8.5pt; font-weight: 700; color: #38bdf8; letter-spacing: 0.06em; text-transform: uppercase; }}
    .mid {{ font-size: 11pt; line-height: 1.35; color: #f8fafc; font-weight: 600; }}
    pre {{ font-family: monospace; font-size: 6pt; line-height: 1.34; background: #020617; border: 1px solid #334155; padding: 6px; border-radius: 6px; white-space: pre-wrap; word-break: break-word; color: #34d399; margin: 0; }}
    code {{ font-family: monospace; font-size: 6.5pt; line-height: 1.35; color: #34d399; background: #020617; padding: 2px 5px; border-radius: 4px; display: inline-block; }}
    .foot {{ font-size: 6.8pt; color: #94a3b8; border-top: 1px solid #1e293b; padding-top: 4px; margin: 0; line-height: 1.28; }}
    </style></head><body>{slide_html}</body></html>"""

    with tempfile.TemporaryDirectory() as tmp:
        hp = Path(tmp) / "slides.html"
        hp.write_text(html, encoding="utf-8")
        subprocess.run(
            [CHROME, "--headless", "--disable-gpu", "--no-sandbox", f"--print-to-pdf={out_pdf}", str(hp)],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )


def main() -> None:
    charts = generate_charts()
    print(f"Generated {len(charts)} dark-theme PNG charts in {CHARTS_DIR}")

    new_rows = []
    start = date(2026, 12, 29)
    days_es = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
    x_checks = []

    for i, tp in enumerate(TOPICS):
        nn = tp["nn"]
        slug = tp["slug"]
        folder = f"{nn}_{slug}"
        d = start + timedelta(days=i)
        chart_url = f"https://raw.githubusercontent.com/wisrovi/wmongo/main/marketing/assets/charts/{tp['chart']}"
        chart2_url = f"https://raw.githubusercontent.com/wisrovi/wmongo/main/marketing/assets/charts/{tp['chart2']}"
        c1_en, c1_es = CHART_LABELS[tp["chart"]]
        c2_en, c2_es = CHART_LABELS[tp["chart2"]]
        snip_en = tp["snippet_12"]
        snip_es = tp["snippet_12_es"]

        assert 10 <= len(snip_en.splitlines()) <= 18, f"{folder} EN snippet lines={len(snip_en.splitlines())}"
        assert 10 <= len(snip_es.splitlines()) <= 18, f"{folder} ES snippet lines={len(snip_es.splitlines())}"

        # 1. LinkedIn (ZERO links in body, NO # headings, NO ``` fences, <=5 hashtags, 7-page A6 PDF)
        li_dir = MKT / "LinkedIn" / folder
        li_dir.mkdir(parents=True, exist_ok=True)
        (li_dir / "title.txt").write_text(tp["title_en"] + "\n", encoding="utf-8")
        (li_dir / "title_es.txt").write_text(tp["title_es"] + "\n", encoding="utf-8")

        li_en = (
            f"{tp['hook_en']}\n\n"
            f"{tp['arch_en']}\n\n"
            f"{tp['tradeoff_en']}\n\n"
            + "\n".join(f"▸ {b}" for b in tp["bullets_en"][:3])
            + f"\n\nInstall: {tp['install_cmd']}\n\nTry & verify in 10 seconds:\n{snip_en}\n\n"
            + "Swipe through the attached 7-slide A6 engineering guide (companion_en.pdf) for the architecture diagram, both verified charts, and full Wisrovi Suite references.\n\n"
            + f"❓ {tp['question_en']}\n\n"
            + "Author: William Steve Rodriguez Villamizar (Wisrovi)\n"
            + "🔗 GitHub repo, PyPI package, Wisrovi Suite portal & ORCID in the first comment and Slide 7 of the attached PDF.\n\n"
            + f"{tp['hashtags_en']}\n"
        )
        li_es = (
            f"{tp['hook_es']}\n\n"
            f"{tp['arch_es']}\n\n"
            f"{tp['tradeoff_es']}\n\n"
            + "\n".join(f"▸ {b}" for b in tp["bullets_es"][:3])
            + f"\n\nInstala: {tp['install_cmd']}\n\nPruébalo y verifícalo en 10 segundos:\n{snip_es}\n\n"
            + "Desliza la guía técnica A6 de 7 diapositivas adjunta (companion_es.pdf) para ver el diagrama de arquitectura, ambos gráficos verificados y las referencias de Suite Wisrovi.\n\n"
            + f"❓ {tp['question_es']}\n\n"
            + "Autor: William Steve Rodriguez Villamizar (Wisrovi)\n"
            + "🔗 Repositorio GitHub, paquete PyPI, portal Suite Wisrovi y ORCID en el primer comentario y en la Diapositiva 7 del PDF adjunto.\n\n"
            + f"{tp['hashtags_es']}\n"
        )
        assert "http://" not in li_en and "https://" not in li_en, f"Link leaked in {folder} LI EN"
        assert "http://" not in li_es and "https://" not in li_es, f"Link leaked in {folder} LI ES"
        assert len(tp["hashtags_en"].split()) <= 5 and len(tp["hashtags_es"].split()) <= 5

        (li_dir / f"{nn}_LI_wmongo_{slug}_en.md").write_text(li_en, encoding="utf-8")
        (li_dir / f"{nn}_LI_wmongo_{slug}_es.md").write_text(li_es, encoding="utf-8")
        render_a6_pdf(tp, "en", li_dir / "companion_en.pdf")
        render_a6_pdf(tp, "es", li_dir / "companion_es.pdf")

        # 2. Medium (3 ### sections + 3 numbered achievements + --- footer)
        med_dir = MKT / "Medium" / folder
        med_dir.mkdir(parents=True, exist_ok=True)
        med_en = (
            f"# {tp['title_en']}\n"
            f"## Architectural Deep Dive: {tp['hook_en']}\n\n"
            f"*By {AUTHOR_EN} · Wisrovi Suite*\n\n"
            f"### 1. The Technical Dilemma\n{tp['dilemma_en']}\n\n{tp['tradeoff_en']}\n\n"
            f"![{c1_en}]({chart_url})\n\n"
            f"### 2. Internal Implementation & Verification\n{tp['arch_en']}\n\n"
            f"```python\n{snip_en}\n```\n\n"
            f"![{c2_en}]({chart2_url})\n\n"
            f"### 3. Key Engineering Highlights (Verified Repo Facts)\n"
            + "\n".join(f"{k}. **{b}**" for k, b in enumerate(tp["bullets_en"][:3], 1))
            + f"\n\n> **Open Technical Question:** {tp['question_en']}\n\n"
            + f"---\n*Install: `{tp['install_cmd']}` · Explore [wisrovi/wmongo]({REPO_URL}) · PyPI: [wmongo]({PYPI_URL}) · Wisrovi Suite: [wisrovi.dev]({SUITE_URL})*\n"
        )
        med_es = (
            f"# {tp['title_es']}\n"
            f"## Inmersión Arquitectónica: {tp['hook_es']}\n\n"
            f"*Por {AUTHOR_ES} · Suite Wisrovi*\n\n"
            f"### 1. El Dilema Técnico\n{tp['dilemma_es']}\n\n{tp['tradeoff_es']}\n\n"
            f"![{c1_es}]({chart_url})\n\n"
            f"### 2. Implementación Interna y Verificación\n{tp['arch_es']}\n\n"
            f"```python\n{snip_es}\n```\n\n"
            f"![{c2_es}]({chart2_url})\n\n"
            f"### 3. Logros Clave de Ingeniería (Hechos Verificados del Repo)\n"
            + "\n".join(f"{k}. **{b}**" for k, b in enumerate(tp["bullets_es"][:3], 1))
            + f"\n\n> **Pregunta Técnica Abierta:** {tp['question_es']}\n\n"
            + f"---\n*Instala: `{tp['install_cmd']}` · Explora [wisrovi/wmongo]({REPO_URL}) · PyPI: [wmongo]({PYPI_URL}) · Suite Wisrovi: [wisrovi.dev]({SUITE_URL})*\n"
        )
        (med_dir / f"{nn}_MED_wmongo_{slug}_en.md").write_text(med_en, encoding="utf-8")
        (med_dir / f"{nn}_MED_wmongo_{slug}_es.md").write_text(med_es, encoding="utf-8")

        # 3. Dev.to (YAML published: false)
        dev_dir = MKT / "Dev.to" / folder
        dev_dir.mkdir(parents=True, exist_ok=True)
        dev_en = (
            f"---\ntitle: \"{tp['title_en']}\"\npublished: false\ntags: {tp['tags_en']}\n---\n\n"
            f"# {tp['title_en']}\n\n"
            f"{tp['hook_en']}\n\n*By {AUTHOR_EN} · Wisrovi Suite*\n\n"
            f"![{c1_en}]({chart_url})\n\n"
            f"## Architecture & Trade-off\n{tp['arch_en']}\n\n{tp['tradeoff_en']}\n\n"
            f"![{c2_en}]({chart2_url})\n\n"
            f"```python\n{snip_en}\n```\n\n"
            f"## Why This Architecture Matters\n"
            + "\n".join(f"- **{b}**" for b in tp["bullets_en"])
            + f"\n\n**Install:** `{tp['install_cmd']}`\n\n"
            + f"**Question for the community:** {tp['question_en']}\n\n"
            + f"- GitHub: {REPO_URL}\n- PyPI: {PYPI_URL}\n- Wisrovi Suite: {SUITE_URL}\n"
        )
        dev_es = (
            f"---\ntitle: \"{tp['title_es']}\"\npublished: false\ntags: {tp['tags_es']}\n---\n\n"
            f"# {tp['title_es']}\n\n"
            f"{tp['hook_es']}\n\n*Por {AUTHOR_ES} · Suite Wisrovi*\n\n"
            f"![{c1_es}]({chart_url})\n\n"
            f"## Arquitectura y Compromiso de Diseño\n{tp['arch_es']}\n\n{tp['tradeoff_es']}\n\n"
            f"![{c2_es}]({chart2_url})\n\n"
            f"```python\n{snip_es}\n```\n\n"
            f"## Por qué esta arquitectura marca la diferencia\n"
            + "\n".join(f"- **{b}**" for b in tp["bullets_es"])
            + f"\n\n**Instalación:** `{tp['install_cmd']}`\n\n"
            + f"**Pregunta para la comunidad:** {tp['question_es']}\n\n"
            + f"- GitHub: {REPO_URL}\n- PyPI: {PYPI_URL}\n- Suite Wisrovi: {SUITE_URL}\n"
        )
        (dev_dir / f"{nn}_DEV_wmongo_{slug}_en.md").write_text(dev_en, encoding="utf-8")
        (dev_dir / f"{nn}_DEV_wmongo_{slug}_es.md").write_text(dev_es, encoding="utf-8")

        # 4. Reddit ([Showcase])
        red_dir = MKT / "Reddit" / folder
        red_dir.mkdir(parents=True, exist_ok=True)
        red_en = (
            f"[Showcase] {tp['title_en']}\n\n"
            f"{tp['hook_en']}\n\n"
            f"**Architecture & Design Trade-off:**\n{tp['arch_en']}\n\n{tp['tradeoff_en']}\n\n"
            f"**Verified Highlights:**\n"
            + "\n".join(f"{k}. {b}" for k, b in enumerate(tp["bullets_en"][:3], 1))
            + f"\n\n**Install:** `{tp['install_cmd']}`\n\n"
            f"**Quick Start:**\n```python\n{snip_en}\n```\n\n"
            f"Architecture charts: {chart_url} | {chart2_url}\n\n"
            f"Feedback welcome — {tp['question_en']}\n\n"
            f"Author: {AUTHOR_EN} | Wisrovi Suite | Repo: {REPO_URL} | PyPI: {PYPI_URL} | Suite: {SUITE_URL}\n"
        )
        red_es = (
            f"Versión en español — {tp['title_es']}\n\n"
            f"{tp['hook_es']}\n\n**Arquitectura y compromiso de diseño:**\n{tp['arch_es']}\n\n{tp['tradeoff_es']}\n\n"
            f"**Aspectos destacados verificados:**\n"
            + "\n".join(f"{k}. {b}" for k, b in enumerate(tp["bullets_es"][:3], 1))
            + f"\n\n**Instalación:** `{tp['install_cmd']}`\n\n"
            f"**Inicio rápido:**\n```python\n{snip_es}\n```\n\n"
            f"Gráficos de arquitectura: {chart_url} | {chart2_url}\n\n"
            f"{tp['question_es']}\n\n"
            f"Autor: {AUTHOR_ES} | Suite Wisrovi | Repo: {REPO_URL} | PyPI: {PYPI_URL} | Suite: {SUITE_URL}\n"
        )
        (red_dir / f"{nn}_RED_wmongo_{slug}_en.md").write_text(red_en, encoding="utf-8")
        (red_dir / f"{nn}_RED_wmongo_{slug}_es_comment.md").write_text(red_es, encoding="utf-8")

        # 5. X (4-tweet thread, EACH tweet <= 280 weighted t.co chars)
        x_dir = MKT / "X" / folder
        x_dir.mkdir(parents=True, exist_ok=True)
        t1_en = tp["x_t1_en"]
        t2_en = tp["x_t2_en"]
        t3_en = (
            f"3/4 MIT · wmongo v1.1.0 · Suite Wisrovi (Wisrovi)\n"
            f"📦 {tp['short_cmd']}\n"
            f"⭐ {REPO_URL}\n"
            f"🐍 {PYPI_URL}\n"
            f"🌐 {SUITE_URL}\n"
            f"🆔 {ORCID_URL}\n"
            f"{tp['hashtags_en']}"
        )
        t4_en = f"4/4 ❓ {tp['question_en']}"
        t1_es = tp["x_t1_es"]
        t2_es = tp["x_t2_es"]
        t3_es = (
            f"3/4 MIT · wmongo v1.1.0 · Suite Wisrovi (Wisrovi)\n"
            f"📦 {tp['short_cmd']}\n"
            f"⭐ {REPO_URL}\n"
            f"🐍 {PYPI_URL}\n"
            f"🌐 {SUITE_URL}\n"
            f"🆔 {ORCID_URL}\n"
            f"{tp['hashtags_es']}"
        )
        t4_es = f"4/4 ❓ {tp['question_es']}"
        for label, tw in [
            (f"{nn}-EN-T1", t1_en), (f"{nn}-EN-T2", t2_en), (f"{nn}-EN-T3", t3_en), (f"{nn}-EN-T4", t4_en),
            (f"{nn}-ES-T1", t1_es), (f"{nn}-ES-T2", t2_es), (f"{nn}-ES-T3", t3_es), (f"{nn}-ES-T4", t4_es),
        ]:
            wl = x_weighted_len(tw)
            x_checks.append((label, wl))
            assert wl <= 280, f"Tweet {label} exceeds 280 weighted chars ({wl})"

        x_en = (
            f"{t1_en}\n\n"
            f"[Attach chart: marketing/assets/charts/{tp['chart']}]\n\n"
            f"{t2_en}\n\n"
            f"[Attach chart: marketing/assets/charts/{tp['chart2']}]\n\n"
            f"{t3_en}\n\n"
            f"{t4_en}\n"
        )
        x_es = (
            f"{t1_es}\n\n"
            f"[Adjuntar gráfico: marketing/assets/charts/{tp['chart']}]\n\n"
            f"{t2_es}\n\n"
            f"[Adjuntar gráfico: marketing/assets/charts/{tp['chart2']}]\n\n"
            f"{t3_es}\n\n"
            f"{t4_es}\n"
        )
        (x_dir / f"{nn}_X_wmongo_{slug}_en.md").write_text(x_en, encoding="utf-8")
        (x_dir / f"{nn}_X_wmongo_{slug}_es.md").write_text(x_es, encoding="utf-8")

        # 6. Indie Hackers
        ih_dir = MKT / "Indie_Hackers" / folder
        ih_dir.mkdir(parents=True, exist_ok=True)
        ih_en = (
            f"Hey builders! 👋\n\n**{tp['title_en']}**\n\n"
            f"{tp['hook_en']}\n\n{tp['arch_en']}\n\n{tp['tradeoff_en']}\n\n"
            f"![{c1_en}]({chart_url})\n![{c2_en}]({chart2_url})\n\n"
            f"**Install:** `{tp['install_cmd']}`\n\n"
            f"```python\n{snip_en}\n```\n\n"
            + "\n".join(f"- {b}" for b in tp["bullets_en"])
            + f"\n\n{tp['question_en']}\n\n"
            + f"Author: {AUTHOR_EN} | Wisrovi Suite | Repo: {REPO_URL} | PyPI: {PYPI_URL} | Suite: {SUITE_URL}\n"
        )
        ih_es = (
            f"¡Hola builders! 👋\n\n**{tp['title_es']}**\n\n"
            f"{tp['hook_es']}\n\n{tp['arch_es']}\n\n{tp['tradeoff_es']}\n\n"
            f"![{c1_es}]({chart_url})\n![{c2_es}]({chart2_url})\n\n"
            f"**Instalación:** `{tp['install_cmd']}`\n\n"
            f"```python\n{snip_es}\n```\n\n"
            + "\n".join(f"- {b}" for b in tp["bullets_es"])
            + f"\n\n{tp['question_es']}\n\n"
            + f"Autor: {AUTHOR_ES} | Suite Wisrovi | Repo: {REPO_URL} | PyPI: {PYPI_URL} | Suite: {SUITE_URL}\n"
        )
        (ih_dir / f"{nn}_IH_wmongo_{slug}_en.md").write_text(ih_en, encoding="utf-8")
        (ih_dir / f"{nn}_IH_wmongo_{slug}_es.md").write_text(ih_es, encoding="utf-8")

        for plat, rel_en, rel_es, pdf_en, pdf_es in [
            ("LinkedIn", f"marketing/LinkedIn/{folder}/{nn}_LI_wmongo_{slug}_en.md", f"marketing/LinkedIn/{folder}/{nn}_LI_wmongo_{slug}_es.md", f"marketing/LinkedIn/{folder}/companion_en.pdf", f"marketing/LinkedIn/{folder}/companion_es.pdf"),
            ("Medium", f"marketing/Medium/{folder}/{nn}_MED_wmongo_{slug}_en.md", f"marketing/Medium/{folder}/{nn}_MED_wmongo_{slug}_es.md", "", ""),
            ("Dev.to", f"marketing/Dev.to/{folder}/{nn}_DEV_wmongo_{slug}_en.md", f"marketing/Dev.to/{folder}/{nn}_DEV_wmongo_{slug}_es.md", "", ""),
            ("Reddit", f"marketing/Reddit/{folder}/{nn}_RED_wmongo_{slug}_en.md", f"marketing/Reddit/{folder}/{nn}_RED_wmongo_{slug}_es_comment.md", "", ""),
            ("X", f"marketing/X/{folder}/{nn}_X_wmongo_{slug}_en.md", f"marketing/X/{folder}/{nn}_X_wmongo_{slug}_es.md", "", ""),
            ("Indie_Hackers", f"marketing/Indie_Hackers/{folder}/{nn}_IH_wmongo_{slug}_en.md", f"marketing/Indie_Hackers/{folder}/{nn}_IH_wmongo_{slug}_es.md", "", ""),
        ]:
            new_rows.append([f"{plat[:3].upper()}-{nn}-EN", i + 1, days_es[d.weekday()], "wmongo", plat, "EN", "09:30 AM CET", "PENDING", d.isoformat(), "", rel_en, pdf_en, PYPI_URL])
            new_rows.append([f"{plat[:3].upper()}-{nn}-ES", i + 1, days_es[d.weekday()], "wmongo", plat, "ES", "16:30 PM CET", "PENDING", d.isoformat(), "", rel_es, pdf_es, PYPI_URL])

    track_csv = MKT / "marketing_master_tracking.csv"
    with open(track_csv, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["ID", "Dia_Campana", "Dia_Semana", "Repo", "Plataforma", "Idioma", "Horario_Sugerido", "Estado", "Fecha_Programada", "URL_Publicacion", "Ruta_Fuente", "PDF_Adjunto", "Notas"])
        w.writerows(new_rows)

    print(f"Rebuilt all {len(TOPICS)} wmongo pillars ({len(new_rows)} social rows)")
    print("X weighted t.co char lengths:", ", ".join(f"{k}={v}" for k, v in x_checks))


if __name__ == "__main__":
    main()
