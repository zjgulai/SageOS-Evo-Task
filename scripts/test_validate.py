#!/usr/bin/env python3
"""Check that document validation detects intended faults."""
import importlib.util
import json
from pathlib import Path
import shutil
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('validator',ROOT/'scripts/validate.py')
validator=importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)


class ValidationTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.root=Path(self.temp.name)/'project'
        shutil.copytree(ROOT,self.root,ignore=shutil.ignore_patterns('.git','__pycache__','.artifacts'))

    def tearDown(self):
        self.temp.cleanup()

    def errors(self):
        return validator.validate(self.root)[0]

    def test_valid_package(self):
        self.assertEqual(self.errors(),[])

    def test_missing_legacy_mapping(self):
        p=self.root/'sources.json';d=json.loads(p.read_text());d['requirements'][0]['newIds']=[];p.write_text(json.dumps(d))
        self.assertTrue(any('Missing legacy mapping' in x for x in self.errors()))

    def test_unknown_legacy_target(self):
        p=self.root/'sources.json';d=json.loads(p.read_text());d['requirements'][0]['newIds']=['EVO-R999'];p.write_text(json.dumps(d))
        self.assertTrue(any('Unknown mapped target' in x for x in self.errors()))

    def test_dependency_cycle(self):
        p=self.root/'03-to-ticket.md';p.write_text(p.read_text().replace('| P0 | 无 | EVO-R001', '| P0 | EVO-T30 | EVO-R001',1))
        self.assertTrue(any('Dependency cycle' in x for x in self.errors()))

    def test_broken_link(self):
        p=self.root/'README.md';p.write_text(p.read_text()+'\n[missing](does-not-exist.md)\n')
        self.assertTrue(any('Broken link' in x for x in self.errors()))

    def test_parallel_spec(self):
        (self.root/'old-to-spec.md').write_text('# obsolete')
        self.assertTrue(any('Parallel specification' in x for x in self.errors()))

    def test_forbidden_file(self):
        (self.root/'.env').write_text('NOT_A_SECRET=fixture\n')
        self.assertTrue(any('Forbidden public file' in x for x in self.errors()))

    def test_private_path(self):
        p=self.root/'README.md';p.write_text(p.read_text()+'\n'+chr(47)+'Users/example/private.md\n')
        self.assertTrue(any('Private local path' in x for x in self.errors()))

    def test_stale_trace(self):
        p=self.root/'traceability.json';d=json.loads(p.read_text());d['tickets'][0]['title']='different';p.write_text(json.dumps(d))
        self.assertTrue(any('Traceability differs' in x for x in self.errors()))

    def test_missing_operation_dependency(self):
        p=self.root/'03-to-ticket.md'
        p.write_text(p.read_text().replace('| EVO-T09、EVO-T10、EVO-T12、EVO-T18 |', '| EVO-T09、EVO-T12、EVO-T18 |',1))
        self.assertTrue(any('Chat recovery missing operation dependency' in x for x in self.errors()))

    def test_missing_ticket_evidence(self):
        p=self.root/'03-to-ticket.md'
        p.write_text(p.read_text().replace('停用自动化不删除流程', '自动化已处理',1))
        self.assertTrue(any('Missing ticket evidence EVO-T06' in x for x in self.errors()))

    def test_missing_review_domain_owner(self):
        p=self.root/'03-to-ticket.md'
        p.write_text(p.read_text().replace('| EVO-R075、EVO-R076、EVO-R077', '| EVO-R076、EVO-R077',1))
        self.assertTrue(any('Missing domain owner EVO-R075' in x for x in self.errors()))

    def test_missing_skill_readiness_dependency(self):
        p=self.root/'03-to-ticket.md'
        p.write_text(p.read_text().replace('| EVO-T01、EVO-T02、EVO-T03、EVO-T05 |', '| EVO-T01、EVO-T02 |',1))
        self.assertTrue(any('Skill readiness missing connection/knowledge dependencies' in x for x in self.errors()))


if __name__=='__main__':unittest.main()
