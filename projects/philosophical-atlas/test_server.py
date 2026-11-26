"""Offline contract tests for the Wikimedia adapter."""
from unittest import TestCase, main
from unittest.mock import patch
import server


class ConceptTests(TestCase):
    def test_wikipedia_and_wikidata(self):
        responses = [
            {'query': {'search': [{'title': 'Autonomy'}]}},
            {'query': {'pages': {'100': {'title': 'Autonomy', 'fullurl': 'https://en.wikipedia.org/wiki/Autonomy', 'links': [{'ns': 0, 'title': 'Agency'}, {'ns': 1, 'title': 'Talk:Autonomy'}, {'ns': 0, 'title': 'Free will'}]}}}},
            {'search': [{'id': 'Q123', 'label': 'Autonomy'}]},
        ]
        with patch.object(server, 'upstream', side_effect=responses):
            result = server.concept_lookup('Autonomy')
        self.assertTrue(result['matched'])
        self.assertEqual(result['links'], ['Agency', 'Free will'])
        self.assertEqual([r['publisher'] for r in result['references']], ['Wikipedia', 'Wikidata'])

    def test_no_match(self):
        with patch.object(server, 'upstream', return_value={'query': {'search': []}}):
            result = server.concept_lookup('Imaginary concept')
        self.assertFalse(result['matched'])
        self.assertEqual(result['references'], [])

    def test_wikidata_failure_keeps_wikipedia(self):
        responses = [
            {'query': {'search': [{'title': 'Ethics'}]}},
            {'query': {'pages': {'10': {'title': 'Ethics', 'links': []}}}},
            OSError('unavailable'),
        ]
        with patch.object(server, 'upstream', side_effect=responses):
            result = server.concept_lookup('Ethics')
        self.assertTrue(result['matched'])
        self.assertEqual(len(result['references']), 1)


if __name__ == '__main__':
    main()
