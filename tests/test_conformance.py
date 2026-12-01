"""Run the Turtle conformance cases against the normative SHACL graph."""

from pathlib import Path
import unittest

from pyshacl import validate
from rdflib import Graph, Namespace, RDF, SH


ROOT = Path(__file__).resolve().parents[1]
TEST = Namespace("urn:rtai:conformance:")


def load(*paths):
    graph = Graph()
    for path in paths:
        graph.parse(ROOT / path, format="turtle")
    return graph


class Conformance(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ontology = load("ontology/rtai.ttl", "ontology/hypotheses.ttl")
        cls.fixture = load("fixtures/snapshot.ttl")
        cls.cases = load("tests/cases.ttl")
        cls.shapes = load("shapes/rtai.shacl.ttl")
        print("RDFLIB_PARSE_OK")

    def test_cases(self):
        cases = sorted(self.cases.subjects(RDF.type, TEST.Case))
        self.assertTrue(cases, "No conformance cases were loaded")
        passed = 0
        for case in cases:
            with self.subTest(case=case.split(":")[-1]):
                data = self.ontology + self.fixture
                for head in self.cases.objects(case, TEST.remove):
                    triple = tuple(self.cases.items(head))
                    self.assertIn(triple, data)
                    data.remove(triple)
                for head in self.cases.objects(case, TEST.add):
                    data.add(tuple(self.cases.items(head)))

                conforms, report, detail = validate(
                    data, shacl_graph=self.shapes, inference="none", meta_shacl=True
                )
                expected = set(self.cases.objects(case, TEST.rejects))
                self.assertEqual(conforms, not expected, detail)
                constraints = set(report.objects(None, SH.sourceShape))
                constraints.update(report.objects(None, SH.sourceConstraint))
                self.assertLessEqual(expected, constraints, detail)
                passed += 1
        print(f"{passed}/{len(cases)} conformance cases passed")
