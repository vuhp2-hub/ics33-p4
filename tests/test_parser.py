#!/usr/bin/env python3

import os
import tempfile
import unittest

from core import Terminal, Variable
from parser import parse_symbol, parse_option_line, load_grammar


class ParseSymbolTests(unittest.TestCase):
    def test_parse_symbol_returns_terminal_for_plain_token(self):
        symbol = parse_symbol("happy")

        self.assertIsInstance(symbol, Terminal)
        self.assertEqual(symbol.get_value(), "happy")

    def test_parse_symbol_returns_variable_for_bracketed_token(self):
        symbol = parse_symbol("[Adjective]")

        self.assertIsInstance(symbol, Variable)
        self.assertEqual(symbol.get_name(), "Adjective")


class ParseOptionLineTests(unittest.TestCase):
    def test_parse_option_line_parses_weight(self):
        option = parse_option_line("3 happy")

        self.assertEqual(option.get_weight(), 3)

    def test_parse_option_line_parses_terminal_symbols(self):
        option = parse_option_line("1 Boo is happy today")
        symbols = option.get_symbols()

        self.assertEqual(len(symbols), 4)
        self.assertIsInstance(symbols[0], Terminal)
        self.assertEqual(symbols[0].get_value(), "Boo")
        self.assertEqual(symbols[1].get_value(), "is")
        self.assertEqual(symbols[2].get_value(), "happy")
        self.assertEqual(symbols[3].get_value(), "today")

    def test_parse_option_line_parses_mixed_symbols(self):
        option = parse_option_line("1 Boo is [Adjective] today")
        symbols = option.get_symbols()

        self.assertEqual(len(symbols), 4)
        self.assertIsInstance(symbols[0], Terminal)
        self.assertIsInstance(symbols[1], Terminal)
        self.assertIsInstance(symbols[2], Variable)
        self.assertIsInstance(symbols[3], Terminal)

        self.assertEqual(symbols[0].get_value(), "Boo")
        self.assertEqual(symbols[1].get_value(), "is")
        self.assertEqual(symbols[2].get_name(), "Adjective")
        self.assertEqual(symbols[3].get_value(), "today")

    def test_parse_option_line_allows_zero_symbols(self):
        option = parse_option_line("7")

        self.assertEqual(option.get_weight(), 7)
        self.assertEqual(option.get_symbols(), [])


class LoadGrammarTests(unittest.TestCase):
    def test_load_grammar_loads_rules_from_file(self):
        grammar_text = """This is a comment

{
HowIsBoo
1 Boo is [Adjective] today
}

More comments here

{
Adjective
3 happy
2 excited
}
"""

        with tempfile.NamedTemporaryFile(
            mode="w", delete=False, encoding="utf-8"
        ) as temp:
            temp.write(grammar_text)
            temp_path = temp.name

        try:
            grammar = load_grammar(temp_path)

            how_is_boo_rule = grammar.get_rule("HowIsBoo")
            adjective_rule = grammar.get_rule("Adjective")

            self.assertEqual(how_is_boo_rule.get_variable_name(), "HowIsBoo")
            self.assertEqual(adjective_rule.get_variable_name(), "Adjective")

            how_is_boo_options = how_is_boo_rule.get_options()
            adjective_options = adjective_rule.get_options()

            self.assertEqual(len(how_is_boo_options), 1)
            self.assertEqual(len(adjective_options), 2)

            first_option_symbols = how_is_boo_options[0].get_symbols()
            self.assertEqual(len(first_option_symbols), 4)
            self.assertEqual(first_option_symbols[0].get_value(), "Boo")
            self.assertEqual(first_option_symbols[1].get_value(), "is")
            self.assertEqual(first_option_symbols[2].get_name(), "Adjective")
            self.assertEqual(first_option_symbols[3].get_value(), "today")

            self.assertEqual(adjective_options[0].get_weight(), 3)
            self.assertEqual(adjective_options[0].get_symbols()[0].get_value(), "happy")

            self.assertEqual(adjective_options[1].get_weight(), 2)
            self.assertEqual(
                adjective_options[1].get_symbols()[0].get_value(), "excited"
            )

        finally:
            os.remove(temp_path)


if __name__ == "__main__":
    unittest.main()
