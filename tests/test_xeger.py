import unittest

from core.xeger import *


class TestLetter(unittest.TestCase):
    def setUp(self):
        self.a = Xeger.Letter('a')
        self.b = Xeger.Letter('b')

    def test_eq(self):
        assert self.a == self.a
        assert self.b == self.b
        assert self.a != self.b

    def test_str(self):
        assert str(self.a) == 'a'

    def test_repr(self):
        assert repr(self.a) == 'Letter(a)'

    def test_hash(self):
        assert hash(self.a) == hash('a')


class TestXeger(unittest.TestCase):
    def setUp(self):
        self.a = Xeger.Letter('a').to_xeger()
        self.b = Xeger.Letter('b').to_xeger()
        self.eps = Xeger.eps()

    def test_mul(self):
        assert str(self.eps * self.eps) == str(self.eps)

    def test_add(self):
        assert str(self.a + self.a) == str(self.a)

    def test_multiple(self):
        assert ((self.eps + self.eps) * self.eps).is_epsilon()

        assert str((self.a + self.b + self.eps) * (self.a + self.b + self.eps)) == 'aa + ab + a + ba + bb + b + eps'


    def test_repr(self):
        assert repr(self.a) == "Reg(a)"

    def test_letters(self):
        assert self.a.is_letter()
        assert self.a.get_letter().value == 'a'
