"""Local HTTP presentation of the DemoBooking fixture; excluded from analysis inputs."""
from __future__ import annotations

import io
import json
import zipfile
from collections import Counter
from html import escape
from pathlib import Path

import yaml
from demobooking import activities, bookings, guests, hotels, loyalty, packages, payments, rooms
from fastapi import FastAPI
from fastapi.openapi.docs import get_swagger_ui_html
from fastapi.responses import FileResponse, HTMLResponse, JSONResponse, Response

from demobooking import invoices
from demobooking import transfers

ROOT = Path(__file__).resolve().parent
app = FastAPI(title='ARQA DemoBooking API — implementation', version='1.0.0',
              description='100 synthetic business operations. /spec shows the intentionally different intended contract.')
app.include_router(bookings.router)
app.include_router(hotels.router)
app.include_router(rooms.router)
app.include_router(guests.router)
app.include_router(payments.router)
app.include_router(invoices.router)
app.include_router(transfers.router)
app.include_router(activities.router)
app.include_router(packages.router)
app.include_router(loyalty.router)


@app.get('/health', include_in_schema=False)
def health():
    """Return a stable identity for local lifecycle and smoke checks."""
    return {'service': 'ARQA DemoBooking API', 'status': 'ok', 'business_operations': 100}


@app.get('/spec.yaml', include_in_schema=False)
def contract_yaml():
    """Serve exact saved contract bytes for URL acquisition."""
    return FileResponse(ROOT / 'openapi.yaml', media_type='application/yaml')


@app.get('/spec-3.0.yaml', include_in_schema=False)
def contract_yaml30():
    """Serve the OpenAPI 3.0 equivalent."""
    return FileResponse(ROOT / 'openapi-3.0.yaml', media_type='application/yaml')


@app.get('/spec.json', include_in_schema=False)
def contract_json():
    """Expose the intended contract separately from FastAPI's implementation."""
    return JSONResponse(yaml.safe_load((ROOT / 'openapi.yaml').read_text(encoding='utf-8')))


@app.get('/spec', include_in_schema=False)
def contract_docs():
    """Display intended operations, including missing endpoints, in Swagger UI."""
    return get_swagger_ui_html(openapi_url='/spec.json', title='ARQA DemoBooking — intended contract')


@app.get('/scenarios.json', include_in_schema=False)
def scenarios():
    """Return the authored scenario catalog, not an analyzer result."""
    return FileResponse(ROOT / 'scenarios.json', media_type='application/json')


@app.get('/source.zip', include_in_schema=False)
def source_archive():
    """Download only explicit analysis sources, excluding HTTP presentation code."""
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, 'w', zipfile.ZIP_DEFLATED) as archive:
        for path in sorted((ROOT / 'demobooking').glob('*.py')):
            archive.write(path, 'demobooking/' + path.name)
    return Response(buffer.getvalue(), media_type='application/zip',
                    headers={'Content-Disposition': 'attachment; filename="demobooking-source.zip"'})


@app.get('/', response_class=HTMLResponse, include_in_schema=False)
def catalog():
    """Render a searchable, offline-readable catalog with evidence coordinates."""
    manifest = json.loads((ROOT / 'scenarios.json').read_text(encoding='utf-8'))
    counts = Counter(case['category'] for case in manifest['cases'])
    rows = []
    for case in manifest['cases']:
        detail = escape(json.dumps(case['changes'], ensure_ascii=False, indent=2))
        rows.append(f'<tr><td>{case["id"]}</td><td>{escape(case["category"])}</td>'
                    f'<td>{case["level"]}</td><td><code>{case["method"]} {case["path"]}</code>'
                    f'<details><summary>Код, контракт и ожидаемые отличия</summary>'
                    f'<p>{escape(str(case["source"]))} · {escape(str(case["function"]))}</p>'
                    f'<p>{escape(str(case["spec_pointer"]))}</p><pre>{detail}</pre></details></td></tr>')
    badges = ' · '.join(f'{escape(key)}: {value}' for key, value in counts.items())
    return '''<!doctype html><html lang="ru"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ARQA DemoBooking API</title><style>
body{font:16px/1.5 system-ui;max-width:1250px;margin:32px auto;padding:0 20px;background:#10151e;color:#e5eaf4}
a{color:#85bdff}nav{display:flex;gap:18px;flex-wrap:wrap}h1{margin-bottom:8px}
table{border-collapse:collapse;width:100%;margin-top:20px}td,th{padding:12px;text-align:left;border:1px solid #384255;vertical-align:top}
input{padding:12px;width:90%;background:#1c2635;color:white;border:1px solid #52637e}
code,pre{font-size:13px}pre{white-space:pre-wrap}summary{cursor:pointer;color:#85bdff}.muted{color:#a8b5cb}
</style><h1>ARQA DemoBooking API</h1>
<p>100 бизнес-операций в коде · 100 в контракте · 10 доменов · OpenAPI 3.0 / 3.1</p>
<nav><a href="/docs">Swagger реализации</a><a href="/spec">Swagger контракта</a>
<a href="/spec.yaml">OpenAPI 3.1 YAML</a><a href="/spec.json">Контракт JSON</a>
<a href="/spec-3.0.yaml">OpenAPI 3.0 YAML</a><a href="/openapi.json">Реализация JSON</a>
<a href="/source.zip">Исходники ZIP</a><a href="/scenarios.json">Каталог JSON</a></nav>
<p>Все данные синтетические. Обработчики проверяют и возвращают DTO; бронирования и платежи не сохраняются.
Swagger использует CDN. YAML, JSON и этот каталог доступны без CDN.</p>
<p class="muted">Каталог описывает заложенные сценарии, а не измеренную полноту анализатора.
Сложные случаи: allOf + refs, discriminated oneOf, рекурсивные схемы, nullable и массивы.</p>
<p class="muted">''' + badges + '''</p>
<label for="filter">Поиск по ID, категории, пути или полю</label><br>
<input id="filter" type="search" placeholder="Например: type_drift, DB-008, payments">
<table><thead><tr><th>ID</th><th>Категория</th><th>Уровень</th><th>Операция и доказательства</th></tr></thead>
<tbody>''' + ''.join(rows) + '''</tbody></table><script>
document.getElementById('filter').addEventListener('input',event=>{
 const query=event.target.value.toLowerCase();
 document.querySelectorAll('tbody tr').forEach(row=>row.hidden=!row.textContent.toLowerCase().includes(query));
});</script></html>'''
