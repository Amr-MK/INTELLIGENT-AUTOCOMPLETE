"""Lightweight unit tests for the two autocomplete approaches."""
import unittest
from autocomplete_project import LinearSearchAutocomplete, TrieAutocomplete, validate_equivalence


class AutocompleteTests(unittest.TestCase):
    def setUp(self):
        # Deliberately include a frequency tie to test alphabetical tie-breaking.
        self.rows = [
            ("computer", 100),
            ("company", 100),
            ("compare", 90),
            ("compact", 80),
            ("compass", 70),
            ("comply", 60),
            ("preach", 50),
            ("prefix", 45),
        ]
        self.rows.sort(key=lambda item: (-item[1], item[0]))
        self.linear = LinearSearchAutocomplete(self.rows)
        self.trie = TrieAutocomplete(self.rows)

    def test_top_five_order_and_tie_break(self):
        self.assertEqual(
            self.linear.suggest("comp"),
            [("company", 100), ("computer", 100), ("compare", 90),
             ("compact", 80), ("compass", 70)],
        )
        self.assertEqual(self.linear.suggest("comp"), self.trie.suggest("comp"))

    def test_case_insensitive_prefix(self):
        self.assertEqual(self.linear.suggest("COMP"), self.trie.suggest("COMP"))
        self.assertEqual(len(self.trie.suggest("COMP")), 5)

    def test_empty_and_missing_prefixes(self):
        self.assertEqual(self.linear.suggest(""), self.trie.suggest(""))
        self.assertEqual(self.trie.suggest("notaword"), [])
        self.assertEqual(self.linear.suggest("notaword"), [])

    def test_equivalence_across_prefixes(self):
        checks = validate_equivalence(
            self.rows, self.linear, self.trie,
            ["c", "co", "comp", "pre", "xyz", ""],
        )
        self.assertGreaterEqual(checks, 6)


if __name__ == "__main__":
    unittest.main(verbosity=2)
