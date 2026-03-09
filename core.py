#!/usr/bin/env python3
"""
This module contains project4's implementation for generating random sentences from a grammar:
The top-level class is Grammar:

Usage:

Grammar({
    'HowIsBoo': Rule(
        'HowIsBoo', [
            Option(1, [
                Terminal('Boo'),
                Terminal('is'),
                Variable('Adjective'),
                Terminal('today')
            ])
        ]
    ),
    'Adjective': Rule('Adjective', [
        Option(3, [Terminal("happy")]),
        Option(3, [Terminal("perfect")]),
        Option(2, [Terminal("excited")])
    ])
})

Why this usage is correct:
1. Each rule describes a variable.
2. That variable can use other variables
3. The other variables can have options for a degree of weighted randomness.
"""

class Terminal:
    """Symbols that cannot be replaced, direct output"""
    def __init__(self):
        pass


class Variable:
    """Symbols meant to be replaced by options, referring to a rule by name"""
    def __init__(self):
        pass

class Option:
    """A (weighted) possible replacement for variable(s) in a rule."""
    def __init__(self):
        pass

class Rule:
    """Rule for one variable, with one or more options"""
    def __init__(self):
        pass

class Grammar:
    """Rules application: mapping variable names to rules."""
    def __init__(self, rules: dict):
        self.rules = rules
    def get_rules(self):
        return self.rules
