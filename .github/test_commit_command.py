"""The existing compliance job must invoke validation, never release."""
import re
import unittest
from pathlib import Path


class CommitCommandTests(unittest.TestCase):
    def test_compliance_action_has_check_command(self):
        workflow = (Path(__file__).resolve().parent / "workflows/conventional-commits.yml").read_text()
        action = re.search(r"uses: cocogitto/cocogitto-action@[^\n]+\n(.*)",
                           workflow, re.S)
        self.assertIsNotNone(action)
        self.assertRegex(action.group(1), r"with:\s+command: check(?:\s|$)")


if __name__ == "__main__":
    unittest.main()
