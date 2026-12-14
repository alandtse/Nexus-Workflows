import importlib.util
import unittest
from pathlib import Path

SCRIPT_PATH = Path(__file__).parents[1] / ".github" / "actions" / "changelog-text" / "changelog_to_text.py"
SPEC = importlib.util.spec_from_file_location("changelog_to_text", SCRIPT_PATH)
changelog = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(changelog)

REPO = "https://github.com/o/r"
PR = f"([#73]({REPO}/issues/73))"
COMMIT = f"([a3711e0]({REPO}/commit/a3711e0c1af7))"


class ReferenceLinkTests(unittest.TestCase):
    def assert_converts(self, markdown, expected):
        self.assertEqual(changelog.markdown_to_plain_text(markdown), expected)

    def test_commit_bullet_keeps_only_the_pull_request(self):
        self.assert_converts(f"* **crash:** log it {PR} {COMMIT}", f"- crash: log it {REPO}/issues/73")

    def test_commit_without_pull_request_keeps_the_commit(self):
        self.assert_converts(f"* log it {COMMIT}", f"- log it {REPO}/commit/a3711e0c1af7")

    def test_closed_issues_are_dropped(self):
        closes = f", closes [#3]({REPO}/issues/3) [o/other#4](https://github.com/o/other/issues/4)"
        self.assert_converts(f"* log it {PR} {COMMIT}{closes}", f"- log it {REPO}/issues/73")

    def test_every_bullet_of_a_crlf_body_is_trimmed(self):
        self.assert_converts(
            f"* one {PR} {COMMIT}\r\n* two {PR} {COMMIT}\r\n",
            f"- one {REPO}/issues/73\r\n- two {REPO}/issues/73",
        )

    def test_version_heading_loses_the_compare_link(self):
        self.assert_converts(f"## [1.2.3]({REPO}/compare/v1.2.2...v1.2.3) (2026-12-14)", "1.2.3 (2026-12-14)")

    def test_links_in_prose_are_kept(self):
        self.assert_converts(
            f"See {PR} {COMMIT}",
            f"See {REPO}/issues/73 {REPO}/commit/a3711e0c1af7",
        )


if __name__ == "__main__":
    unittest.main()
