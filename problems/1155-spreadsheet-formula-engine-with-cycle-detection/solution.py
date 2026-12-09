import re

_TOKEN = re.compile(r"\s*(?:([A-Z]+[0-9]+)|([0-9]+)|([+\-*]))")


class CycleError(Exception):
    pass


class Value:
    def __init__(self, data=0, _children=(), _op=""):
        self.data = data
        self._prev = list(_children)
        self._op = _op

    def __add__(self, other):
        return Value(_children=(self, other), _op="+")

    def __sub__(self, other):
        return Value(_children=(self, other), _op="-")

    def __mul__(self, other):
        return Value(_children=(self, other), _op="*")

    def _forward(self):
        if self._op == "+":
            self.data = self._prev[0].data + self._prev[1].data
        elif self._op == "-":
            self.data = self._prev[0].data - self._prev[1].data
        elif self._op == "*":
            self.data = self._prev[0].data * self._prev[1].data
        elif self._op == "cell":
            self.data = self._prev[0].data if self._prev else 0
      
    def forward(self):
        topo, state = [], {}         

        def build_topo(v):
            s = state.get(id(v))
            if s == 2:
                return
            if s == 1:
                raise CycleError()   
            state[id(v)] = 1
            for child in v._prev:
                build_topo(child)
            state[id(v)] = 2
            topo.append(v)

        build_topo(self)
        for v in topo:                
            v._forward()
        return self.data


class Cell(Value):

    def __init__(self, name):
        super().__init__(_op="cell")
        self.name = name

    def assign(self, expr_node):
        self._prev = [expr_node]      


def evaluate(operations):
    cells = {}

    def cell(name):
        if name not in cells:
            cells[name] = Cell(name)  
        return cells[name]

    def build(expr):
        tokens = []
        pos, expr = 0, expr.rstrip()
        while pos < len(expr):
            m = _TOKEN.match(expr, pos)
            if not m:
                raise ValueError(f"Bad formula: {expr!r}")
            tokens.append(m.groups())
            pos = m.end()

        i = 0

        def operand():
            nonlocal i
            ref, num, op = tokens[i]
            i += 1
            if ref:
                return cell(ref)
            if num:
                return Value(int(num))
            raise ValueError(f"Expected operand, got {op!r}")

        def term():
            nonlocal i
            node = operand()
            while i < len(tokens) and tokens[i][2] == "*":
                i += 1
                node = node * operand()
            return node

        node = term()
        while i < len(tokens):
            op = tokens[i][2]
            i += 1
            if op == "+":
                node = node + term()
            elif op == "-":
                node = node - term()
            else:
                raise ValueError(f"Unexpected token in {expr!r}")
        return node

    results = []
    for op in operations:
        if op[0] == "set":
            _, name, raw = op
            node = build(raw[1:]) if raw.startswith("=") else Value(int(raw))
            cell(name).assign(node)
        elif op[0] == "get":
            try:
                results.append(cell(op[1]).forward())
            except CycleError:
                results.append("CYCLE")
        else:
            raise ValueError(f"Unknown operation {op[0]!r}")
    return results