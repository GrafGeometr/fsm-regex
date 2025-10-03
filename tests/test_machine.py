from unittest import TestCase

from core.machine import *


class TestMachine(TestCase):
    def setUp(self):
        self.a = Xeger.Letter('a').to_xeger()
        self.b = Xeger.Letter('b').to_xeger()

        self.eps = Xeger.eps()

        self.alphabet = {Xeger.Letter('a'), Xeger.Letter('b')}

    def test_simple(self):
        machine = Machine.from_xeger(self.a, self.alphabet)

        assert machine.get_start() == machine.states.states[0]

        machine.remove_epsilons()

        assert len(machine.states) == 2

        machine.determinize()

        for state in machine.states:
            assert len(state > machine.edges) == 2

    def test_star(self):
        r = star(self.a + self.b)

        machine = Machine.from_xeger(r, self.alphabet)

        machine.remove_epsilons()
        machine.determinize()
        machine.minimize()

        assert len(machine.states) == 1

        start = machine.states.states[0]

        assert start.state_type.is_start()
        assert start.state_type.is_end()
        assert len(start > machine.edges) == 2

    def test_homework(self):
        a = self.a
        b = self.b

        s = star(a + b)

        r = s * a * s * a * s + s * b * s * b * s * b * s

        machine = Machine.from_xeger(r, alphabet=self.alphabet)

        machine.remove_epsilons()
        machine.determinize()
        machine.minimize()

        assert len(machine.states) == 7
        assert len([state for state in machine.states if state.state_type.is_start()]) == 1
        assert len([state for state in machine.states if state.state_type.is_end()]) == 1
