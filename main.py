from core import *

b = Xeger.Letter('b').to_xeger()
a = Xeger.Letter('a').to_xeger()
eps = Xeger.eps()

s = star(a + b)

r = s * a * s * a * s + s * b * s * b * s * b * s

machine = Machine.from_xeger(r, alphabet={Xeger.Letter('b'), Xeger.Letter('a')})

machine.remove_epsilons()
machine.determinize()
machine.minimize()

print(machine)
