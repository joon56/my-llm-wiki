import re
import unittest

from distill_tool import (CITED_STEM, add_memo, classify, insert_links, lean, list_field,
                          privacy_hits, strip_code)


class TestClassify(unittest.TestCase):
    def test_kinds(self):
        self.assertEqual(classify(1, [], 10), ("skip", 0))
        self.assertEqual(classify(3, [], 10), ("new", 0))
        self.assertEqual(classify(3, [(False, 10)], 10), ("raw", 0))
        self.assertEqual(classify(3, [(True, 8), (False, 20)], 20), ("grown", 8))
        self.assertEqual(classify(3, [(True, 20)], 20), ("done", 20))


class TestLean(unittest.TestCase):
    def test_starts_at_offset_and_drops_tools(self):
        turns = [{"role": "user", "texts": ["a"], "tools": []},
                 {"role": "assistant", "texts": [], "tools": ["- tool"]},
                 {"role": "assistant", "texts": ["b" * 50], "tools": ["- tool"]}]
        out = lean(turns, 1, asst_cap=10)
        self.assertNotIn("USER", out)
        self.assertIn("[3] CLAUDE", out)
        self.assertNotIn("tool", out)
        self.assertIn("cut 40 chars", out)


class TestInsertLinks(unittest.TestCase):
    def test_appends_to_existing_section_only(self):
        text = "# M\n\n## A\n\n- [[x]]\n\n## A B\n\n- [[y]]\n"
        out = insert_links(text, "A", ["z", "x"])
        self.assertIn("## A\n\n- [[x]]\n- [[z]]\n\n## A B", out)
        self.assertEqual(out.count("[[x]]"), 1)

    def test_creates_missing_section(self):
        out = insert_links("# M\n\n## A\n\n- [[x]]\n", "New", ["n"])
        self.assertTrue(out.endswith("## New\n\n- [[n]]\n"))


class TestPrivacy(unittest.TestCase):
    def test_pii_and_terms_with_allowlist(self):
        terms = [re.compile("secret-id", re.I)]
        text = "mail a@b.com, public me@pub.io, id 2021123456, SECRET-ID"
        hits = privacy_hits(text, terms, ["me@pub.io"])
        self.assertEqual(len(hits), 3)
        self.assertFalse(any("me@pub.io" in h for h in hits))


class TestCitedStem(unittest.TestCase):
    def test_archive_names_flagged_outside_code_only(self):
        cited = "- [[2026-07-01 secret project kickoff (1234abcd)]]"
        example = "```\n[[2026-07-01 example (9f558c28)]]\n```\nsee `[[2026-07-01 x (aaaaaaaa)]]`"
        self.assertTrue(CITED_STEM.search(strip_code(cited)))
        self.assertFalse(CITED_STEM.search(strip_code(example)))
        self.assertFalse(CITED_STEM.search(strip_code("- 관련: [[리더보드 제출은 사전등록된 실험이다]]")))


class TestFrontmatterHelpers(unittest.TestCase):
    def test_list_field_crlf(self):
        front = "---\r\ntags:\r\n  - a/b\r\n  - c\r\nsessions:\r\n  - 1234abcd\r\n"
        self.assertEqual(list_field(front, "tags"), ["a/b", "c"])
        self.assertEqual(list_field(front, "sessions"), ["1234abcd"])

    def test_add_memo_appends_once(self):
        text = "- 핵심 교훈:: [[A]]\n- 관련 노트:: \n"
        out = add_memo(add_memo(text, "핵심 교훈", ["A", "B"]), "관련 노트", ["C"])
        self.assertIn("- 핵심 교훈:: [[A]], [[B]]\n", out)
        self.assertIn("- 관련 노트:: [[C]]\n", out)


if __name__ == "__main__":
    unittest.main()
