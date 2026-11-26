"""Offline contract tests for the philosophy-filtered Wikimedia adapter."""
from unittest import TestCase, main
from unittest.mock import patch
import server


class ConceptTests(TestCase):
    def test_filters_irrelevant_outbound_articles(self):
        responses = [
            {'query': {'search': [{'title': 'Autonomy'}]}},
            {'query': {'pages': {'100': {'title': 'Autonomy',
                'fullurl': 'https://en.wikipedia.org/wiki/Autonomy',
                'links': [{'ns': 0, 'title': 'Agency'}, {'ns': 0, 'title': 'Free will'},
                          {'ns': 0, 'title': 'Aeolian Islands'},
                          {'ns': 0, 'title': '2009 Baseball World Cup'}]}}}},
            {'query': {'pages': {
                '1': {'title': 'Agency', 'categories': [{'title': 'Category:Philosophy of action'}]},
                '2': {'title': 'Free will', 'categories': [{'title': 'Category:Free will'}]},
                '3': {'title': 'Aeolian Islands', 'categories': [{'title': 'Category:Islands of Italy'}]},
                '4': {'title': '2009 Baseball World Cup', 'categories': [{'title': 'Category:Baseball tournaments'}]},
            }}},
            {'search': [{'id': 'Q123', 'label': 'Autonomy'}]},
        ]
        with patch.object(server, 'upstream', side_effect=responses):
            result = server.concept_lookup('Autonomy')
        self.assertEqual(result['links'], ['Agency', 'Free will'])
        self.assertEqual(result['candidates_checked'], 4)
        self.assertEqual(result['filter'], 'philosophy_categories_v1')
        self.assertEqual([r['publisher'] for r in result['references']], ['Wikipedia', 'Wikidata'])

    def test_no_match(self):
        with patch.object(server, 'upstream', return_value={'query': {'search': []}}):
            result = server.concept_lookup('Imaginary concept')
        self.assertFalse(result['matched'])
        self.assertEqual(result['references'], [])

    def test_no_category_match_means_no_auto_nodes(self):
        responses = [
            {'query': {'search': [{'title': 'Ethics'}]}},
            {'query': {'pages': {'10': {'title': 'Ethics', 'links': [{'ns': 0, 'title': 'Baseball'}]}}}},
            {'query': {'pages': {'11': {'title': 'Baseball', 'categories': [{'title': 'Category:Sports'}]}}}},
            OSError('unavailable'),
        ]
        with patch.object(server, 'upstream', side_effect=responses):
            result = server.concept_lookup('Ethics')
        self.assertEqual(result['links'], [])
        self.assertEqual(len(result['references']), 1)

    def test_failed_category_lookup_fails_closed(self):
        responses = [
            {'query': {'search': [{'title': 'Autonomy'}]}},
            {'query': {'pages': {'10': {'title': 'Autonomy', 'links': [{'ns': 0, 'title': 'Aeolian Islands'}]}}}},
            OSError('unavailable'), OSError('unavailable'),
        ]
        with patch.object(server, 'upstream', side_effect=responses):
            result = server.concept_lookup('Autonomy')
        self.assertEqual(result['links'], [])


if __name__ == '__main__':
    main()
