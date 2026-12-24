import unittest
from unittest.mock import Mock

from conversation_manager import ConversationManager


class ImageQuotaTest(unittest.TestCase):
    def test_charge_only_appended_pairs(self):
        manager = ConversationManager(Mock(), "sample", "")
        contents = manager.prepare_contents([("a",), ("b",)], [], "", 0, ["one"], "")
        self.assertEqual(sum(item["type"] == "image_url" for item in contents), 1)
        self.assertEqual(manager.total_image_quota, 8)

    def test_new_question_has_fresh_budget(self):
        agent = Mock()
        agent.ask_gpt.return_value = (True, 1, {}, "Final Answer: yes")
        manager = ConversationManager(agent, "sample", "")
        manager.total_image_quota = 0
        manager.manage_conversation("next", "image", 1)
        self.assertEqual(manager.total_image_quota, 9)
