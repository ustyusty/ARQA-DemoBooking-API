"""Offline behavioral and fixture integrity checks; no analyzer or LLM required."""
from __future__ import annotations

import ast
import io
import json
import unittest
import zipfile
from collections import Counter
from pathlib import Path

import jsonschema
import yaml
from fastapi.testclient import TestClient

from build_demo import generate
from service import app

ROOT = Path(__file__).resolve().parent
METHODS = {'get', 'post', 'put', 'patch', 'delete', 'head', 'options'}


def operations(document):
    """Read operation identities without counting documentation helpers."""
    return {(method.upper(), path) for path, item in document['paths'].items()
            for method in item if method in METHODS}


def refs_resolve(document):
    """Verify every local ref and discriminator target resolves physically."""
    def visit(value):
        if isinstance(value, dict):
            for key, item in value.items():
                if key == '$ref' or (key in {'card', 'cash'} and isinstance(item, str) and item.startswith('#/')):
                    target = document
                    for part in item.removeprefix('#/').split('/'):
                        target = target[part.replace('~1', '/').replace('~0', '~')]
                else:
                    visit(item)
        elif isinstance(value, list):
            for item in value:
                visit(item)
    visit(document)


class DemoTests(unittest.TestCase):
    """Exercise all 100 operations and both sides of intentional differences."""

    @classmethod
    def setUpClass(cls):
        cls.client = TestClient(app)
        cls.actual = cls.client.get('/openapi.json').json()
        cls.contract = yaml.safe_load((ROOT / 'openapi.yaml').read_text(encoding='utf-8'))
        cls.manifest = json.loads((ROOT / 'scenarios.json').read_text(encoding='utf-8'))

    def test_operation_counts_and_membership(self):
        actual, intended = operations(self.actual), operations(self.contract)
        self.assertEqual((len(actual), len(intended), len(actual & intended)), (100, 100, 90))
        cases = self.manifest['cases']
        self.assertEqual(len({case['id'] for case in cases}), 110)
        self.assertEqual(actual - intended, {(case['method'], case['path']) for case in cases if case['category'] == 'ghost_endpoint'})
        self.assertEqual(intended - actual, {(case['method'], case['path']) for case in cases if case['category'] == 'missing_endpoint'})
        counts = Counter(change['category'] for case in cases for change in case['changes'])
        for category in self.manifest['labels']:
            if category not in {'complex', 'control'}:
                self.assertGreater(counts[category], 0)

    def test_all_business_operations_return_valid_implementation_responses(self):
        for case in self.manifest['cases']:
            if case['category'] == 'missing_endpoint':
                self.assertEqual(self.client.get(case['path']).status_code, 404)
                continue
            with self.subTest(case=case['id']):
                operation = self.actual['paths'][case['path']]['post']
                required_query = {parameter['name']: 'demo' for parameter in operation.get('parameters', [])
                                  if parameter['in'] == 'query' and parameter.get('required')}
                response = self.client.post(case['path'], params=required_query, json={'name': 'Synthetic guest'})
                self.assertEqual(response.status_code, 201 if case['category'] == 'status_code_drift' else 200, response.text)
                schema = self.actual['paths'][case['path']]['post']['responses'][str(response.status_code)]['content']['application/json']['schema']
                jsonschema.Draft202012Validator({**schema, 'components': self.actual['components']}).validate(response.json())

    def test_validation_is_live(self):
        self.assertEqual(self.client.post('/api/v1/bookings/create', json={}).status_code, 422)
        self.assertEqual(self.client.post('/api/v1/hotels/create').status_code, 422)
        self.assertEqual(self.client.post('/api/v1/rooms/create', json={}).status_code, 422)
        self.assertEqual(self.client.post('/api/v1/bookings/search?limit=0').status_code, 422)
        self.assertEqual(self.client.post('/api/v1/bookings/preview', json={'payment': {'kind': 'bitcoin'}}).status_code, 422)
        response = self.client.post('/api/v1/bookings/preview', json={'payment': {'kind': 'card', 'installments': 3}, 'itinerary': {'name': 'trip', 'children': [{'name': 'hotel'}]}})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()['payment']['installments'], 3)
        self.assertEqual(response.json()['itinerary']['children'][0]['name'], 'hotel')

    def test_contract_controls_accept_runtime_response(self):
        for case in self.manifest['cases']:
            if case['category'] != 'control':
                continue
            operation = self.contract['paths'][case['path']]['post']
            response = self.client.post(case['path'], json={})
            schema = operation['responses']['200']['content']['application/json']['schema']
            validator = jsonschema.Draft202012Validator({**schema, 'components': self.contract['components']}, format_checker=jsonschema.FormatChecker())
            validator.validate(response.json())
            self.assertEqual(operation['parameters'][0]['name'], 'limit')

    def test_specifications_refs_and_json_schema(self):
        for name in ['openapi.yaml', 'openapi-3.0.yaml']:
            spec = yaml.safe_load((ROOT / name).read_text(encoding='utf-8'))
            refs_resolve(spec)
            self.assertEqual(len(operations(spec)), 100)
            if spec['openapi'].startswith('3.1'):
                for schema in spec['components']['schemas'].values():
                    jsonschema.Draft202012Validator.check_schema(schema)
            else:
                self.assertNotIn("type: 'null'", (ROOT / name).read_text(encoding='utf-8'))

    def test_manifest_coordinates_and_scale(self):
        source_files = list((ROOT / 'demobooking').glob('*.py'))
        self.assertGreaterEqual(sum(len(path.read_text(encoding='utf-8').splitlines()) for path in source_files), 20000)
        for case in self.manifest['cases']:
            if case['source']:
                source = (ROOT / case['source']).read_text(encoding='utf-8')
                functions = {node.name: node.lineno for node in ast.parse(source).body if isinstance(node, ast.FunctionDef)}
                self.assertEqual(functions[case['function']], case['source_line'])
            if case['spec_pointer']:
                target = self.contract
                for part in case['spec_pointer'][2:].split('/'):
                    target = target[part.replace('~1', '/').replace('~0', '~')]
                self.assertEqual(target['x-demo-case'], case['id'])

    def test_downloads_and_documentation(self):
        self.assertEqual(self.client.get('/spec.yaml').content, (ROOT / 'openapi.yaml').read_bytes())
        self.assertEqual(self.client.get('/spec-3.0.yaml').content, (ROOT / 'openapi-3.0.yaml').read_bytes())
        self.assertEqual(self.client.get('/spec.json').json(), self.contract)
        for url in ['/', '/docs', '/spec', '/redoc', '/health', '/scenarios.json']:
            self.assertEqual(self.client.get(url).status_code, 200, url)
        with zipfile.ZipFile(io.BytesIO(self.client.get('/source.zip').content)) as archive:
            self.assertEqual(len(archive.namelist()), 12)
            self.assertTrue(all(name.startswith('demobooking/') and name.endswith('.py') for name in archive.namelist()))

    def test_reproducible_fixture(self):
        for name, text in generate().items():
            self.assertEqual((ROOT / name).read_text(encoding='utf-8'), text, name)


if __name__ == '__main__':
    unittest.main(verbosity=2)
