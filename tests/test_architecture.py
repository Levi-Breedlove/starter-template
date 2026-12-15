"""Offline checks for the portable rendering contract. No AWS access."""
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import architecture
import bootstrap


class DiagramTests(unittest.TestCase):
    def setUp(self):
        self.model = json.loads((ROOT / 'templates/architecture.json').read_bytes())
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)

    def test_planned_install_includes_cli_and_same_example(self):
        writes = bootstrap.build_plan(ROOT, self.base, 'greenfield', visible_records=True).writes
        names = {w.relative: w.content for w in writes}
        for path in ('scripts/architecture.py', 'scripts/architecture.mjs', 'templates/architecture.json',
                     'docs/reference/architecture-diagrams.md'):
            self.assertIn('.aws-workflow/' + path, names)
        self.assertEqual(json.loads(names['.aws-workflow/templates/architecture.json']), self.model)
        self.assertNotIn('docs/diagrams/architecture.json', names)

    def test_unreviewed_artwork_fails_closed(self):
        archive = self.base / 'icons.zip'
        archive.write_bytes(b'unknown')
        with self.assertRaisesRegex(ValueError, 'Unrecognized'):
            architecture.load_art(archive, self.model)

    @unittest.skipUnless(shutil.which('node'), 'Node is used only for diagram regeneration')
    def test_geometry_and_editable_endpoints(self):
        icons = {n['icon']: dict(group='Service', name=n['icon'], image='PHN2Zy8+')
                 for n in self.model['diagram']['nodes']}
        self.model['name'] = 'Orders & returns <sample>'
        files = architecture.render(self.model, icons)
        self.assertEqual(files, architecture.render(self.model, icons))
        svg = ET.fromstring(files['architecture.svg'])
        self.assertIn(self.model['name'], svg.find('{*}title').text)
        self.assertEqual({i.get('width') for i in svg.findall('.//{*}image')}, {'48'})
        drawio = ET.fromstring(files['architecture.drawio'])
        ids = {cell.get('id') for cell in drawio.iter('mxCell')}
        edges = [c for c in drawio.iter('mxCell') if c.get('edge') == '1']
        self.assertEqual(len(edges), len(self.model['diagram']['links']))
        for item, edge in zip(self.model['diagram']['links'], edges):
            for key, attr in (('from', 'source'), ('to', 'target')):
                self.assertEqual('node-' + item[key], edge.get(attr))
                self.assertIn(edge.get(attr), ids)
        self.model['diagram']['nodes'][1]['id'] = 'people'
        with self.assertRaisesRegex(ValueError, 'unique short'):
            architecture.render(self.model, icons)

    @unittest.skipUnless(os.environ.get('AWS_ICONS_ZIP') and shutil.which('node'), 'local approved artwork required')
    def test_approved_archive(self):
        archive = Path(os.environ['AWS_ICONS_ZIP'])
        self.assertEqual(len(architecture.load_art(archive, None)), 859)
        icons = architecture.load_art(archive, self.model)
        content = architecture.render(self.model, icons)
        svg = ET.fromstring(content['architecture.svg'])
        self.assertEqual(len(svg.findall('.//{*}image')), 10)
        self.assertEqual({i.get('width') for i in svg.findall('.//{*}image')}, {'32', '48'})
        self.assertTrue(all(i.get('{http://www.w3.org/1999/xlink}href', '').startswith('data:image/svg+xml;base64,')
                            for i in svg.findall('.//{*}image')))


if __name__ == '__main__':
    unittest.main()
