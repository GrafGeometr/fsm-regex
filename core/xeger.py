class Xeger:
    class Letter:
        value: "str"

        def __init__(self, value: "str"):
            self.value = value

        def to_xeger(self):
            return Xeger(Xeger.Mul(self))

        def __eq__(self, other):
            return self.value == other.value if isinstance(other, Xeger.Letter) else False

        def __str__(self) -> str:
            return self.value

        def __repr__(self) -> str:
            return f"Letter({self.value})"

        def __hash__(self) -> int:
            return hash(self.value)

    class Star:
        value: "Xeger"

        def __init__(self, value: "Xeger"):
            self.value = value

        def to_xeger(self):
            return Xeger(Xeger.Mul(self))

        def __eq__(self, other):
            return self.value == other.value if isinstance(other, Xeger.Letter) else False

        def __str__(self) -> str:
            return f"({self.value})^*"

        def __repr__(self) -> str:
            return f"Star({self.value})"

    class Mul:
        value: "list[Xeger.Letter | Xeger.Star]"

        def __init__(self, *values: "Xeger.Letter | Xeger.Star"):
            self.value = list(values)

        def __eq__(self, other: "Xeger.Mul") -> bool:
            return self.value == other.value

        def __add__(self, other: "Xeger.Mul") -> "Xeger.Mul":
            return Xeger.Mul(*(self.value + other.value))

        def __len__(self) -> "int":
            return len(self.value)

        def __iter__(self):
            return iter(self.value)

    value: "list[Xeger.Mul]"

    def __init__(self, *values: "Xeger.Mul"):
        self.value = list(values)

    def fix(self) -> "Xeger":
        res = []
        for mul in self.value:
            if not any(mul == mul1 for mul1 in res):
                res.append(mul)

        return Xeger(*res)

    def __add__(self, other: "Xeger") -> "Xeger":
        return Xeger(*(self.value + other.value)).fix()

    def __mul__(self, other: "Xeger") -> "Xeger":
        return Xeger(*(x + y for x in self.value for y in other.value)).fix()

    def __str__(self) -> "str":
        return " + ".join("eps" if len(mul) == 0 else ''.join(map(str, mul)) for mul in self.value)

    def __repr__(self) -> "str":
        return f"Reg({self})"

    @staticmethod
    def eps() -> "Xeger":
        return Xeger(Xeger.Mul())

    def is_epsilon(self) -> bool:
        return len(self.value) == 1 and self.value[0] == Xeger.Mul()

    def is_letter(self) -> bool:
        return len(self.value) == 1 and len(self.value[0]) == 1 and isinstance(self.value[0].value[0], Xeger.Letter)

    def get_letter(self) -> "Xeger.Letter":
        if not self.is_letter():
            raise Exception(f"Cannot get letter of {self}")
        return self.value[0].value[0]


def star(rg: "Xeger") -> Xeger:
    return Xeger.Star(rg).to_xeger()
