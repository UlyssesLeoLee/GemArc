"""Guard the always-loaded GemArc agent entrypoint against context bloat."""
from pathlib import Path
import unittest

REPO_ROOT = Path(__file__).resolve().parents[1]
AGENTS = REPO_ROOT / "AGENTS.md"
MAX_BYTES = 8 * 1024


class AgentContextBudgetTests(unittest.TestCase):
    def test_root_agent_entrypoint_stays_within_budget(self):
        self.assertTrue(AGENTS.is_file(), "root AGENTS.md is the project entrypoint")
        size = AGENTS.stat().st_size
        self.assertLessEqual(
            size,
            MAX_BYTES,
            f"AGENTS.md is {size} bytes; limit is {MAX_BYTES}. "
            "Move task-specific guidance to the relevant docs or skills.",
        )


if __name__ == "__main__":
    unittest.main()
