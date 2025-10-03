from core import *

# Создание регулярного выражения (a*a+b)*
a = Xeger.Letter('a').to_xeger()
b = Xeger.Letter('b').to_xeger()
expr = star(a * a + b)

# Создание автомата
alphabet = {Xeger.Letter('a'), Xeger.Letter('b')}
machine = Machine.from_xeger(expr, alphabet)

# Удаление ε-переходов и детерминизация
machine.remove_epsilons()
machine.determinize()

# Минимизация
machine.minimize()

# Вывод автомата на консоль
print(machine)