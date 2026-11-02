"""Reproduce the synthetic DemoBooking fixture from authored scenario definitions.

This builds test inputs, never detector output or a measured acceptance oracle.
Existing outputs are preserved unless --overwrite is explicitly supplied.
"""

from __future__ import annotations

import argparse
import ast
import copy
import json
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent
DOMAINS = ['bookings', 'hotels', 'rooms', 'guests', 'payments', 'invoices',
           'transfers', 'activities', 'packages', 'loyalty']
ACTIONS = ['search', 'create', 'update', 'quote', 'confirm', 'cancel',
           'availability', 'preview', 'validate', 'internal-reconcile']
CATEGORIES = ['parameter_drift', 'required_drift', 'nullability_drift',
              'type_drift', 'additive_drift', 'destructive_drift',
              'status_code_drift', 'complex', 'control', 'ghost_endpoint']
LABELS = {
    'missing_endpoint': 'Операция есть только в спецификации',
    'ghost_endpoint': 'Операция есть только в коде',
    'parameter_drift': 'Параметры или media type тела отличаются',
    'required_drift': 'Отличается обязательность',
    'nullability_drift': 'Отличается допустимость null',
    'type_drift': 'Отличается тип, формат или enum',
    'additive_drift': 'В коде добавлено поле или тело',
    'destructive_drift': 'В коде отсутствует поле или тело',
    'status_code_drift': 'Отличаются коды ответа',
    'complex': 'Несколько изменений во вложенных схемах',
    'control': 'Контрольное совпадение',
}


def field_definitions():
    """Return explicit Python and independently authored OpenAPI field definitions."""
    return [
        ('reference', 'str', "'demo-001'", {'type': 'string'}, 'Business reference'),
        ('name', 'str', "'Demo booking'", {'type': 'string'}, 'Display name'),
        ('quantity', 'int', '1', {'type': 'integer'}, 'Number of units'),
        ('amount', 'float', '100.0', {'type': 'number'}, 'Price in currency units'),
        ('currency', "Literal['RUB', 'USD', 'EUR']", "'RUB'", {'type': 'string', 'enum': ['RUB', 'USD', 'EUR']}, 'ISO currency'),
        ('status', "Literal['draft', 'confirmed', 'cancelled']", "'draft'", {'type': 'string', 'enum': ['draft', 'confirmed', 'cancelled']}, 'Booking status'),
        ('note', 'str | None', 'None', {'anyOf': [{'type': 'string'}, {'type': 'null'}]}, 'Optional traveller note'),
        ('start_date', 'date', "date(2026, 12, 1)", {'type': 'string', 'format': 'date'}, 'Service start date'),
        ('end_date', 'date', "date(2026, 12, 2)", {'type': 'string', 'format': 'date'}, 'Service end date'),
        ('created_at', 'datetime', "datetime(2026, 11, 2, tzinfo=timezone.utc)", {'type': 'string', 'format': 'date-time'}, 'Creation timestamp'),
        ('active', 'bool', 'True', {'type': 'boolean'}, 'Whether the request is active'),
        ('adults', 'int', '2', {'type': 'integer'}, 'Adult traveller count'),
        ('children', 'int', '0', {'type': 'integer'}, 'Child traveller count'),
        ('nights', 'int', '1', {'type': 'integer'}, 'Duration in nights'),
        ('discount', 'float', '0.0', {'type': 'number'}, 'Discount amount'),
        ('tax', 'float', '0.0', {'type': 'number'}, 'Tax amount'),
        ('locale', 'str', "'ru-RU'", {'type': 'string'}, 'Customer locale'),
        ('timezone_name', 'str', "'Asia/Novosibirsk'", {'type': 'string'}, 'Customer timezone'),
        ('channel', "Literal['web', 'mobile', 'agent']", "'web'", {'type': 'string', 'enum': ['web', 'mobile', 'agent']}, 'Sales channel'),
        ('supplier_reference', 'str', "'supplier-001'", {'type': 'string'}, 'Supplier reference'),
        ('cancellation_reason', 'str', "''", {'type': 'string'}, 'Cancellation explanation'),
        ('billing_reference', 'str', "'bill-001'", {'type': 'string'}, 'Billing reference'),
        ('contact', 'Contact', 'Contact()', {'$ref': '#/components/schemas/Contact'}, 'Nested traveller contact'),
        ('payment', "Annotated[CardPayment | CashPayment, Field(discriminator='kind')]", 'CashPayment()', {'oneOf': [{'$ref': '#/components/schemas/CardPayment'}, {'$ref': '#/components/schemas/CashPayment'}], 'discriminator': {'propertyName': 'kind', 'mapping': {'card': '#/components/schemas/CardPayment', 'cash': '#/components/schemas/CashPayment'}}}, 'Discriminated payment method'),
        ('tags', 'list[str]', '[]', {'type': 'array', 'items': {'type': 'string'}}, 'Search labels'),
        ('itinerary', 'TreeNode | None', 'None', {'anyOf': [{'$ref': '#/components/schemas/TreeNode'}, {'type': 'null'}]}, 'Recursive itinerary'),
    ]


SHARED_CODE = '''"""Shared nested, discriminated and recursive fixture schemas."""
from __future__ import annotations
from typing import Literal
from pydantic import BaseModel, Field


class Contact(BaseModel):
    """Traveller contact; note allows null in the implementation."""
    name: str = 'Demo Guest'
    note: str | None = None


class CardPayment(BaseModel):
    """Synthetic card token; never a real card number."""
    kind: Literal['card'] = 'card'
    token: str = 'synthetic-token'
    installments: int = 1


class CashPayment(BaseModel):
    """Cash payment branch."""
    kind: Literal['cash'] = 'cash'
    receipt: str = 'synthetic-receipt'


class TreeNode(BaseModel):
    """Recursive itinerary; finite default prevents recursive construction."""
    name: str = 'journey'
    children: list[TreeNode] = Field(default_factory=list)
'''


def shared_schemas():
    """Describe nested contract inputs without consulting FastAPI's output."""
    return {
        'Contact': {'type': 'object', 'properties': {'name': {'type': 'string'}, 'note': {'anyOf': [{'type': 'string'}, {'type': 'null'}]}}},
        'CardPayment': {'type': 'object', 'properties': {'kind': {'type': 'string', 'enum': ['card']}, 'token': {'type': 'string'}, 'installments': {'type': 'integer'}}},
        'CashPayment': {'type': 'object', 'properties': {'kind': {'type': 'string', 'enum': ['cash']}, 'receipt': {'type': 'string'}}},
        'TreeNode': {'type': 'object', 'properties': {'name': {'type': 'string'}, 'children': {'type': 'array', 'items': {'$ref': '#/components/schemas/TreeNode'}}}},
    }


def to_30(value):
    """Translate the authored fixture subset to OpenAPI 3.0 nullable syntax."""
    if isinstance(value, list):
        return [to_30(item) for item in value]
    if not isinstance(value, dict):
        return value
    value = {key: to_30(item) for key, item in value.items()}
    branches = value.get('anyOf', [])
    if len(branches) == 2 and {'type': 'null'} in branches:
        branch = next(item for item in branches if item != {'type': 'null'})
        value.pop('anyOf')
        if '$ref' in branch:
            # Separate null branch avoids nullable/allOf intersection rejecting null.
            value['anyOf'] = [branch, {'type': 'object', 'nullable': True, 'enum': [None]}]
        else:
            value.update(branch, nullable=True)
    return value


def generate():
    """Return source, contract and evidence artifacts as a path-to-text map."""
    files = {'demobooking/__init__.py': '"""ARQA DemoBooking synthetic service."""\n',
             'demobooking/shared.py': SHARED_CODE}
    schemas = shared_schemas()
    paths, cases = {}, []
    for domain_index, domain in enumerate(DOMAINS):
        source = [f'"""Explicit {domain} routes and models for static analysis."""',
                  'from datetime import date, datetime, timezone',
                  'from typing import Annotated, Literal',
                  'from fastapi import APIRouter, Body, Cookie, Header, HTTPException, Query',
                  'from pydantic import BaseModel, Field',
                  'from demobooking.shared import Contact, CardPayment, CashPayment, TreeNode',
                  '', 'router = APIRouter()', '']
        for index, action in enumerate(ACTIONS):
            number = domain_index * 10 + index + 1
            case_id = f'DB-{number:03d}'
            category = CATEGORIES[index]
            prefix = domain.title() + action.title().replace('-', '')
            request_name, response_name = prefix + 'Request', prefix + 'Response'
            path = f'/api/v1/{domain}/{action}'
            required_name = index == 1 and domain_index % 3 == 0
            no_code_body = index == 5 and domain_index % 2 == 1
            code_status = 201 if index == 6 else 200
            edits = []
            for model_name, direction in [(request_name, 'request'), (response_name, 'response')]:
                source.extend([f'class {model_name}(BaseModel):',
                               f'    """{domain} {action}: explicit {direction} contract."""'])
                properties, required = {}, []
                for name, annotation, default, schema, description in field_definitions():
                    if required_name and direction == 'request' and name == 'name':
                        default = '...'
                        required.append(name)
                    source.extend([f'    {name}: {annotation} = Field(',
                                   f'        {default},',
                                   f'        description={description!r},', '    )'])
                    properties[name] = copy.deepcopy(schema)
                    properties[name]['description'] = description
                source.append('')
                schemas[model_name] = {'type': 'object', 'properties': properties}
                if required:
                    schemas[model_name]['required'] = required
            params = [{'name': 'limit', 'in': 'query', 'required': False, 'schema': {'type': 'integer', 'default': 20, 'minimum': 1, 'maximum': 100}}]
            extra_signature = ''
            if index == 0:
                location = ['query', 'header', 'cookie'][domain_index % 3]
                factory = {'query': 'Query', 'header': 'Header', 'cookie': 'Cookie'}[location]
                extra_signature = f", campaign: str = {factory}('demo')"
                if domain_index % 4 == 3:
                    params.append({'name': 'legacy_campaign', 'in': location, 'schema': {'type': 'string'}})
                edits.append({'category': category, 'where': f'parameters/{location}', 'spec': 'campaign отсутствует или переименован', 'code': 'campaign: str, default=demo'})
            if index == 1 and domain_index % 3 == 2:
                extra_signature = ', tenant: str = Query(...)'
                params.append({'name': 'tenant', 'in': 'query', 'required': False, 'schema': {'type': 'string'}})
                edits.append({'category': category, 'where': 'parameters/query/tenant/required', 'spec': False, 'code': True})
            body_required = index == 1 and domain_index % 3 == 1
            body_signature = f'payload: {request_name}' if body_required else f'payload: {request_name} | None = Body(None)'
            signature = '' if no_code_body else body_signature + ', '
            source.extend([f'@router.post({path!r}, response_model={response_name}, status_code={code_status}, tags=[{domain!r}])',
                           f'def {domain}_{action.replace("-", "_")}({signature}limit: int = Query(20, ge=1, le=100){extra_signature}) -> {response_name}:',
                           f'    """{case_id}: {LABELS[category]}."""',
                           '    if limit < 1 or limit > 100:',
                           "        raise HTTPException(status_code=422, detail='limit outside 1..100')"])
            if no_code_body:
                source.append(f'    return {response_name}()')
            else:
                source.extend(['    values = payload.model_dump() if payload is not None else {}',
                               f'    return {response_name}(**values)'])
            source.append('')
            pointer = '#/paths/' + path.replace('~', '~0').replace('/', '~1') + '/post'
            operation = {'operationId': f'{domain}_{action.replace("-", "_")}',
                         'summary': f'{case_id} — {domain}: {action}',
                         'description': LABELS[category] + '. Ручное описание для проверки сохранности.',
                         'tags': [domain], 'x-demo-case': case_id,
                         'parameters': params,
                         'requestBody': {'required': body_required, 'content': {'application/json': {'schema': {'$ref': f'#/components/schemas/{request_name}'} if body_required else {'anyOf': [{'$ref': f'#/components/schemas/{request_name}'}, {'type': 'null'}]}}}},
                         'responses': {str(code_status): {'description': 'Успешный результат', 'content': {'application/json': {'schema': {'$ref': f'#/components/schemas/{response_name}'}}}},
                                       '422': {'description': 'Ошибка валидации'}}}
            req = schemas[request_name]
            res = schemas[response_name]
            direction = 'response' if domain_index % 2 else 'request'
            target_name = response_name if direction == 'response' else request_name
            target = schemas[target_name]
            if index == 0 and domain_index >= 6:
                operation['requestBody']['content']['application/xml'] = operation['requestBody']['content'].pop('application/json')
                edits.append({'category': category, 'where': pointer + '/requestBody/content', 'spec': 'application/xml', 'code': 'application/json'})
            if index == 1 and required_name:
                req.pop('required')
                edits.append({'category': category, 'where': f'#/components/schemas/{request_name}/required', 'spec': [], 'code': ['name']})
            elif index == 1 and body_required:
                operation['requestBody']['required'] = False
                edits.append({'category': category, 'where': pointer + '/requestBody/required', 'spec': False, 'code': True})
            elif index == 2:
                target['properties']['note'] = {'type': 'string', 'description': 'Contract forbids null'}
                edits.append({'category': category, 'where': f'#/components/schemas/{target_name}/properties/note', 'spec': 'string', 'code': 'string | null'})
            elif index == 3:
                field, replacement = [
                    ('quantity', {'type': 'string'}),
                    ('start_date', {'type': 'string', 'format': 'date-time'}),
                    ('status', {'type': 'string', 'enum': ['draft', 'confirmed']}),
                    ('tags', {'type': 'array', 'items': {'type': 'integer'}}),
                    ('amount', {'type': 'integer'}),
                ][domain_index % 5]
                target['properties'][field] = replacement
                edits.append({'category': category, 'where': f'#/components/schemas/{target_name}/properties/{field}', 'spec': replacement, 'code': next(f[3] for f in field_definitions() if f[0] == field)})
            elif index == 4:
                if domain_index % 2:
                    operation.pop('requestBody')
                    edits.append({'category': category, 'where': pointer + '/requestBody', 'spec': 'absent', 'code': request_name})
                else:
                    target['properties'].pop('supplier_reference')
                    edits.append({'category': category, 'where': f'#/components/schemas/{target_name}/properties/supplier_reference', 'spec': 'absent', 'code': 'string'})
            elif index == 5:
                if no_code_body:
                    edits.append({'category': category, 'where': pointer + '/requestBody', 'spec': request_name, 'code': 'absent'})
                else:
                    target['properties']['legacy_code'] = {'type': 'string'}
                    edits.append({'category': category, 'where': f'#/components/schemas/{target_name}/properties/legacy_code', 'spec': 'string', 'code': 'absent'})
            elif index == 6:
                operation['responses']['200'] = operation['responses'].pop('201')
                operation['responses']['404'] = {'description': 'Contract-only not found'}
                edits.append({'category': category, 'where': pointer + '/responses', 'spec': ['200', '404', '422'], 'code': ['201', '422']})
            elif index == 7:
                # Local copies isolate advanced drift from all other operations.
                contact_name, card_name = prefix + 'Contact', prefix + 'CardPayment'
                schemas[contact_name] = copy.deepcopy(schemas['Contact'])
                schemas[contact_name]['properties']['note'] = {'type': 'string'}
                schemas[card_name] = copy.deepcopy(schemas['CardPayment'])
                schemas[card_name]['properties']['installments'] = {'type': 'string'}
                target['properties']['contact'] = {'allOf': [{'$ref': f'#/components/schemas/{contact_name}'}]}
                payment = target['properties']['payment']
                payment['oneOf'][0]['$ref'] = f'#/components/schemas/{card_name}'
                payment['discriminator']['mapping']['card'] = f'#/components/schemas/{card_name}'
                edits.extend([
                    {'category': 'nullability_drift', 'where': f'#/components/schemas/{contact_name}/properties/note', 'spec': 'string', 'code': 'string | null'},
                    {'category': 'type_drift', 'where': f'#/components/schemas/{card_name}/properties/installments', 'spec': 'string', 'code': 'integer'},
                ])
            if index != 9:
                paths[path] = {'post': operation}
            else:
                edits.append({'category': 'ghost_endpoint', 'where': pointer, 'spec': 'absent', 'code': 'POST ' + path})
            cases.append({'id': case_id, 'category': category, 'level': 'advanced' if index == 7 else 'basic' if domain_index < 3 else 'intermediate',
                          'method': 'POST', 'path': path, 'source': f'demobooking/{domain}.py',
                          'function': f'{domain}_{action.replace("-", "_")}', 'spec_pointer': pointer if index != 9 else None,
                          'changes': edits, 'direction': direction})
        missing_path = f'/api/v1/{domain}/legacy-export'
        missing_id = f'DB-{101 + domain_index:03d}'
        paths[missing_path] = {'get': {'operationId': domain + '_legacy_export', 'summary': missing_id + ' — spec only',
                                      'tags': [domain], 'x-demo-case': missing_id,
                                      'responses': {'200': {'description': 'Legacy export'}}}}
        cases.append({'id': missing_id, 'category': 'missing_endpoint', 'level': 'basic', 'method': 'GET', 'path': missing_path,
                      'source': None, 'function': None, 'spec_pointer': '#/paths/' + missing_path.replace('/', '~1') + '/get',
                      'changes': [{'category': 'missing_endpoint', 'spec': 'GET ' + missing_path, 'code': 'absent'}]})
        source_text = '\n'.join(source) + '\n'
        files[f'demobooking/{domain}.py'] = source_text
        functions = {node.name: node.lineno for node in ast.parse(source_text).body if isinstance(node, ast.FunctionDef)}
        for case in cases:
            if case['source'] == f'demobooking/{domain}.py':
                case['source_line'] = functions[case['function']]
    spec = {'openapi': '3.1.0', 'info': {'title': 'ARQA DemoBooking API', 'version': '1.0.0',
            'description': 'Synthetic intended contract. Deliberately differs from implementation; not generated from detector findings.'},
            'servers': [{'url': 'http://127.0.0.1:8091'}], 'paths': paths, 'components': {'schemas': schemas},
            'x-demo-purpose': 'Preserve this manual annotation during proposed fixes.'}
    files['openapi.yaml'] = '# Authored synthetic contract — intentional drift, do not auto-align.\n' + yaml.safe_dump(spec, sort_keys=False, allow_unicode=True)
    spec30 = to_30(copy.deepcopy(spec))
    spec30['openapi'] = '3.0.3'
    files['openapi-3.0.yaml'] = '# Equivalent OpenAPI 3.0 fixture.\n' + yaml.safe_dump(spec30, sort_keys=False, allow_unicode=True)
    files['scenarios.json'] = json.dumps({'title': 'ARQA DemoBooking scenarios', 'provenance': 'authored fixture design, not detector findings',
                                        'warning': 'Complex schemas may exceed analyzer coverage. This manifest is not a claim of detector recall.',
                                        'labels': LABELS, 'cases': cases}, ensure_ascii=False, indent=2) + '\n'
    return files


def main():
    """Write the reproducible fixture, protecting any manually edited output."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--overwrite', action='store_true', help='Explicitly replace generated fixture files')
    options = parser.parse_args()
    outputs = generate()
    conflicts = [name for name, content in outputs.items() if (ROOT / name).exists() and (ROOT / name).read_text(encoding='utf-8') != content]
    if conflicts and not options.overwrite:
        parser.error('Existing edited files preserved: ' + ', '.join(conflicts))
    for name, content in outputs.items():
        target = ROOT / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding='utf-8', newline='\n')
    print(f'Generated {len(outputs)} files')


if __name__ == '__main__':
    main()
