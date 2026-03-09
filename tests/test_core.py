#!/usr/bin/env python3

import unittest

from core import Terminal, Variable, Option, Rule, Grammar


class TerminalTests(unittest.TestCase):
    def test_terminal_generate_yields_its_value(self):
        terminal = Terminal("happy")

        result = list(terminal.generate(None))

        self.assertEqual(result, ["happy"])


class OptionTests(unittest.TestCase):
    def test_option_generate_yields_symbols_in_order(self):
        option = Option(
            1, [Terminal("Boo"), Terminal("is"), Terminal("happy"), Terminal("today")]
        )

        result = list(option.generate(None))

        self.assertEqual(result, ["Boo", "is", "happy", "today"])


class VariableTests(unittest.TestCase):
    def test_variable_generate_uses_matching_rule(self):
        grammar = Grammar(
            {"Adjective": Rule("Adjective", [Option(1, [Terminal("happy")])])}
        )

        variable = Variable("Adjective")

        result = list(variable.generate(grammar))

        self.assertEqual(result, ["happy"])


class GrammarTests(unittest.TestCase):
    def test_grammar_generate_starts_from_given_variable(self):
        grammar = Grammar(
            {
                "HowIsBoo": Rule(
                    "HowIsBoo",
                    [
                        Option(
                            1,
                            [
                                Terminal("Boo"),
                                Terminal("is"),
                                Variable("Adjective"),
                                Terminal("today"),
                            ],
                        )
                    ],
                ),
                "Adjective": Rule("Adjective", [Option(1, [Terminal("perfect")])]),
            }
        )

        result = list(grammar.generate("HowIsBoo"))

        self.assertEqual(result, ["Boo", "is", "perfect", "today"])

    def test_get_rule_returns_matching_rule(self):
        rule = Rule("Adjective", [Option(1, [Terminal("happy")])])
        grammar = Grammar({"Adjective": rule})

        result = grammar.get_rule("Adjective")

        self.assertIs(result, rule)


class RuleTests(unittest.TestCase):
    def test_rule_generate_with_one_option_uses_that_option(self):
        rule = Rule("Adjective", [Option(5, [Terminal("excited")])])
        grammar = Grammar({})

        result = list(rule.generate(grammar))

        self.assertEqual(result, ["excited"])


class FakeChooser:
    def __init__(self, index):
        self.index = index

    def __call__(self, options, weights=None, k=1):
        return [options[self.index]]


class RuleRandomTests(unittest.TestCase):
    def test_rule_chooses_first_option_with_fake_chooser(self):
        rule = Rule(
            "Adjective",
            [Option(1, [Terminal("happy")]), Option(1, [Terminal("excited")])],
        )

        grammar = Grammar({})
        chooser = FakeChooser(0)
        result = list(rule.generate(grammar, chooser))
        self.assertEqual(result, ["happy"])

    def test_rule_chooses_second_option_with_fake_chooser(self):
        rule = Rule(
            "Adjective",
            [Option(1, [Terminal("happy")]), Option(1, [Terminal("excited")])],
        )

        grammar = Grammar({})
        chooser = FakeChooser(1)
        result = list(rule.generate(grammar, chooser))
        self.assertEqual(result, ["excited"])


class GrammarChooserTests(unittest.TestCase):
    def test_full_generation_with_fake_choice(self):
        grammar = Grammar(
            {
                "Start": Rule(
                    "Start",
                    [
                        Option(1, [Variable("Adj")]),
                    ],
                ),
                "Adj": Rule(
                    "Adj",
                    [Option(1, [Terminal("happy")]), Option(1, [Terminal("perfect")])],
                ),
            }
        )

        chooser = FakeChooser(0)
        result = list(grammar.generate("Start", chooser))
        self.assertEqual(result, ["happy"])


if __name__ == "__main__":
    unittest.main()
