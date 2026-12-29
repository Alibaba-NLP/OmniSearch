import unittest
from unittest.mock import patch

from conversation_manager import ConversationManager


class SearchQueryTest(unittest.TestCase):
    def test_retrieval_removes_the_action_delimiter_only(self):
        manager = ConversationManager(None, "test", "")
        cases = [
            ("Text Retrieval", 'site:example.org "opening hours" 10:30'),
            ("Image Retrieval with Text Query", '"clock showing 10:30"'),
            ("Text Retrieval", "size > 20"),
        ]
        for action, query in cases:
            with self.subTest(action=action, query=query), patch("conversation_manager.fine_search") as search:
                manager.handle_retrieval(f"<Search>\n{action}: {query}", "", 1)
                expected = query[1:-1] if query.startswith('"') else query
                self.assertEqual(search.call_args.args[0], expected)
