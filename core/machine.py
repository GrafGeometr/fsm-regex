from queue import Queue

from core.xeger import *


class Machine:
    class StateId:
        value: int

        def __init__(self, value: int):
            self.value = value

        total_states = 0

        @staticmethod
        def new() -> "Machine.StateId":
            res = Machine.StateId(Machine.StateId.total_states)
            Machine.StateId.total_states += 1
            return res

        def __eq__(self, other: "Machine.StateId") -> bool:
            return self.value == other.value

        def __repr__(self) -> str:
            return f"StateId({self.value})"

        def __str__(self) -> str:
            return f"StateId({self.value})"

        def __hash__(self) -> int:
            return self.value

    class StateType:
        values: set[int]

        def __init__(self, value: set[int]):
            self.value = value

        @staticmethod
        def start() -> "Machine.StateType":
            return Machine.StateType({-1})

        @staticmethod
        def end() -> "Machine.StateType":
            return Machine.StateType({-2})

        @staticmethod
        def default() -> "Machine.StateType":
            return Machine.StateType(set())

        def __add__(self, other: "Machine.StateType") -> "Machine.StateType":
            return Machine.StateType(self.value.union(other.value))

        def __mul__(self, other: "Machine.StateType") -> "Machine.StateType":
            return Machine.StateType(self.value.intersection(other.value))

        def __le__(self, other: "Machine.StateType") -> bool:
            return self.value.issubset(other.value)

        def is_start(self) -> bool:
            return Machine.StateType.start() <= self

        def is_end(self) -> bool:
            return Machine.StateType.end() <= self

        def __repr__(self) -> str:
            return f"StateType({self.value})"

        def __str__(self) -> str:
            return f"StateType({self.value})"

    class State:
        state_id: "Machine.StateId"
        state_type: "Machine.StateType"

        def __init__(self, state_id: "Machine.StateId", state_type: "Machine.StateType"):
            self.state_id = state_id
            self.state_type = state_type

        def __repr__(self) -> str:
            return f"State({self.state_id}, {self.state_type})"

        def __str__(self) -> str:
            return f"State({self.state_id}, {self.state_type})"

        def __gt__(self, edges: "Machine.Edges") -> list["Machine.Edge"]:
            if self.state_id not in edges.morf_map:
                edges.morf_map[self.state_id] = []

            return edges.morf_map[self.state_id]

        def __lt__(self, edge: "Machine.Edges") -> list["Machine.Edge"]:
            if self.state_id not in edge.to_map:
                edge.to_map[self.state_id] = []

            return edge.morf_map[self.state_id]

        def __eq__(self, other: "Machine.State") -> bool:
            return self.state_id == other.state_id

        def __hash__(self) -> int:
            return self.state_id.value

        @staticmethod
        def new() -> "Machine.State":
            return Machine.State(Machine.StateId.new(), Machine.StateType.default())

        def make_starting(self):
            self.state_type = self.state_type.start() + self.state_type

        def make_ending(self):
            self.state_type = self.state_type.end() + self.state_type

    class States:
        states: "list[Machine.State]"

        def __init__(self, states: "list[Machine.State]" = None):
            self.states = states if states is not None else []

        def add_state(self, state_id: "Machine.StateId", state_type: "Machine.StateType") -> "Machine.State":
            state = Machine.State(state_id, state_type)
            self.states.append(state)
            return state

        def new_state(self) -> "Machine.State":
            state = Machine.State.new()
            self.states.append(state)
            return state

        def __len__(self) -> int:
            return len(self.states)

        def __iter__(self):
            return iter(self.states)

        def get_by_id(self, state_id: "Machine.StateId") -> "Machine.State":
            return [state for state in self.states if state.state_id == state_id][0]

    class Edge:
        morf: "Machine.State"
        by: "Xeger"
        to: "Machine.State"

        def __init__(self, morf: "Machine.State", by: "Xeger", to: "Machine.State"):
            self.to = to
            self.by = by
            self.morf = morf

        def __repr__(self) -> str:
            return f"Edge({self.to}, {self.by})"

        def __str__(self) -> str:
            return f"Edge({self.to}, {self.by})"

        def __eq__(self, other: "Machine.Edge") -> bool:
            return (self.to, self.by.value, self.morf) == (other.to, other.by.value, other.morf)

    class Edges:
        to_map: "dict[Machine.StateId, list[Machine.Edge]]"
        morf_map: "dict[Machine.StateId, list[Machine.Edge]]"

        def __init__(self, to_map=None, morf_map=None):
            self.to_map = {} if to_map is None else to_map
            self.morf_map = {} if morf_map is None else morf_map

        def add_edge(self, morf: "Machine.State", by: "Xeger", to: "Machine.State") -> "Machine.Edge":
            edge = Machine.Edge(morf, by, to)

            if edge.to.state_id not in self.to_map:
                self.to_map[edge.to.state_id] = [edge]
            elif edge not in self.to_map[edge.to.state_id]:
                self.to_map[edge.to.state_id].append(edge)

            if edge.morf.state_id not in self.morf_map:
                self.morf_map[edge.morf.state_id] = [edge]
            elif edge not in self.morf_map[edge.morf.state_id]:
                self.morf_map[edge.morf.state_id].append(edge)

            return edge

    states: "Machine.States"
    edges: "Machine.Edges"

    def __init__(self, states: "Machine.States", edges: "Machine.Edges", alphabet: "set[Xeger.Letter]"):
        self.states = states
        self.edges = edges
        self.alphabet = alphabet

    @staticmethod
    def from_xeger(xeger: "Xeger", alphabet: set[Xeger.Letter]) -> "Machine":
        states = Machine.States()
        edges = Machine.Edges()

        def builder(part: "Xeger", start: Machine.State, end: Machine.State):
            for mul in part.value:
                cur = start
                for elem in mul.value:
                    if isinstance(elem, Xeger.Letter):
                        nxt = states.new_state()

                        edges.add_edge(cur, elem.to_xeger(), nxt)
                        cur = nxt
                    if isinstance(elem, Xeger.Star):
                        start2 = states.new_state()
                        end2 = states.new_state()

                        nxt = states.new_state()

                        builder(elem.value, start2, end2)

                        edges.add_edge(cur, Xeger.eps(), nxt)
                        edges.add_edge(nxt, Xeger.eps(), cur)

                        edges.add_edge(cur, Xeger.eps(), start2)

                        edges.add_edge(end2, Xeger.eps(), nxt)

                        cur = nxt

                edges.add_edge(cur, Xeger.eps(), end)

        true_start = states.new_state()
        true_end = states.new_state()

        true_start.make_starting()

        true_end.make_ending()

        builder(xeger, true_start, true_end)

        return Machine(states, edges, alphabet)

    def get_start(self) -> "Machine.State":
        return [state for state in self.states if state.state_type.is_start()][0]

    def __str__(self) -> str:
        return "\n".join(
            str(state) + ": " + ', '.join(
                "(" + str(e.by) + ", " + str(e.to.state_id) + ")" for e in state > self.edges) for state in self.states
        )

    def remove_epsilons(self):
        def one_iteration():
            for state in self.states:
                process_one_state(state)

        def process_one_state(state: "Machine.State"):
            for edge in state > self.edges:
                if edge.to.state_type.is_end() and edge.by.is_epsilon():
                    edge.morf.make_ending()

                if edge.by.is_epsilon():
                    for edge2 in edge.to > self.edges:
                        if not edge2.by.is_epsilon():
                            self.edges.add_edge(state, edge2.by, edge2.to)

        for _ in range(len(self.states)):
            one_iteration()

        for state in self.states:
            self.edges.to_map[state.state_id] = [edge for edge in state > self.edges if not edge.by.is_epsilon()]
            self.edges.morf_map[state.state_id] = [edge for edge in self.edges > state if not edge.by.is_epsilon()]

        self.remove_unreachable()

    def remove_unreachable(self):
        used: set[Machine.StateId] = set()

        q: Queue[Machine.StateId] = Queue()

        q.put(self.get_start().state_id)

        while not q.empty():
            state_id = q.get()

            if state_id in used:
                continue

            used.add(state_id)

            state = self.states.get_by_id(state_id)

            for edge in state > self.edges:
                q.put(edge.to.state_id)

        for state in self.states:
            if state.state_id in used:
                continue
            self.edges.to_map.pop(state.state_id)
            self.edges.morf_map.pop(state.state_id)
        self.states.states = [state for state in self.states if state.state_id in used]

    def determinize(self):
        result = Machine(Machine.States(), Machine.Edges(), self.alphabet)

        sets_to_nums: dict[frozenset[Machine.StateId], Machine.StateId] = {}
        nums_to_sets: dict[Machine.StateId, frozenset[Machine.StateId]] = {}

        def is_terminal_set(*states_list: Machine.State) -> bool:
            return any(state.state_type.is_end() for state in states_list)

        def add_set_state(*states_list: Machine.State) -> "Machine.State":
            state = result.states.new_state()

            if is_terminal_set(*states_list):
                state.make_ending()

            states_set = frozenset(map(lambda st: st.state_id, states_list))

            nums_to_sets[state.state_id] = states_set
            sets_to_nums[states_set] = state.state_id

            return state

        def get_set_state(*states_list: Machine.State) -> "Machine.State":
            states_set = frozenset(map(lambda state: state.state_id, states_list))

            if states_set in sets_to_nums:
                return result.states.get_by_id(sets_to_nums[states_set])

            return add_set_state(*states_list)

        start = add_set_state(self.get_start())
        start.make_starting()

        alphabet = self.alphabet

        q: Queue[Machine.State] = Queue()
        q.put(start)

        used = set()

        while not q.empty():
            state = q.get()

            if state in used:
                continue

            used.add(state)

            edge_map: dict[Xeger.Letter, list[Machine.State]] = {letter: [] for letter in alphabet}

            for real_state_id in nums_to_sets[state.state_id]:
                real_state = self.states.get_by_id(real_state_id)

                for edge in real_state < self.edges:
                    if edge.to not in edge_map[edge.by.get_letter()]:
                        edge_map[edge.by.get_letter()].append(edge.to)

            for letter in alphabet:
                to_state = get_set_state(*edge_map[letter])

                q.put(to_state)

                result.edges.add_edge(state, letter.to_xeger(), to_state)

        self.states = result.states
        self.edges = result.edges

        self.remove_unreachable()

    def minimize(self):
        alphabet = self.alphabet

        def get_kind(st: Machine.State) -> int:
            return list(st.state_type.value.difference({-1, -2}))[0]

        def iteration(machine: Machine) -> "int":
            kinds_dict: "dict[machine.StateId, tuple[int]]" = {}

            for state in machine.states:
                s: list[int] = [get_kind(state)]
                for c in alphabet:
                    for edge in state > self.edges:
                        if edge.by.get_letter() == c:
                            s.append(get_kind(edge.to))
                kinds_dict[state.state_id] = tuple(s)

            cnt = -1

            another_kinds_dict: dict[tuple[int], int] = {}

            for state in machine.states:
                kind = kinds_dict[state.state_id]

                if kind not in another_kinds_dict:
                    cnt += 1
                    another_kinds_dict[kind] = cnt

                resulting_kind = {another_kinds_dict[kind]}
                if state.state_type.is_start():
                    resulting_kind.add(-1)
                if state.state_type.is_end():
                    resulting_kind.add(-2)

                state.state_type.value = resulting_kind

            return cnt + 1

        tmp = self
        for state in tmp.states:
            if not state.state_type.is_end():
                state.state_type.value.add(0)
            else:
                state.state_type.value.add(1)

        kinds_cnt = int(any(0 in state.state_type.value for state in tmp.states)) + int(
            any(1 in state.state_type.value for state in tmp.states))

        while True:
            new_kinds = iteration(tmp)
            if new_kinds == kinds_cnt:
                break

            kinds_cnt = new_kinds

        result = Machine(Machine.States(), Machine.Edges(), self.alphabet)

        kinds: dict[int, list[Machine.State]] = {}
        for state in tmp.states:
            kind = get_kind(state)
            if kind not in kinds:
                kinds[kind] = []
            kinds[kind].append(state)

        for kind, states in kinds.items():

            state = result.states.add_state(Machine.StateId(kind), Machine.StateType(set()))

            if any(state.state_type.is_start() for state in states):
                state.make_starting()

            if any(state.state_type.is_end() for state in states):
                state.make_ending()

        for state in result.states:
            for st in kinds[state.state_id.value]:
                for edge in st > tmp.edges:
                    result.edges.add_edge(state, edge.by, result.states.get_by_id(Machine.StateId(get_kind(edge.to))))

        self.states = result.states
        self.edges = result.edges
