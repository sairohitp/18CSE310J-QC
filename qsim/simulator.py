"""State-vector simulator.

Qubit 0 is the least significant bit of the basis-state index, so the state
|q1 q0> = |10> has index 2.
"""
import cmath
import math
import random

S2 = 1 / math.sqrt(2)
GATES = {
    "X": ((0, 1), (1, 0)),
    "Y": ((0, -1j), (1j, 0)),
    "Z": ((1, 0), (0, -1)),
    "H": ((S2, S2), (S2, -S2)),
    "S": ((1, 0), (0, 1j)),
    "T": ((1, 0), (0, cmath.exp(1j * math.pi / 4))),
}


class Circuit:
    def __init__(self, qubits: int):
        if qubits < 1:
            raise ValueError("a circuit needs at least one qubit")
        self.n = qubits
        self.state = [0j] * (2 ** qubits)
        self.state[0] = 1 + 0j

    def _check(self, *qubits: int) -> None:
        for q in qubits:
            if not 0 <= q < self.n:
                raise IndexError(f"qubit {q} is out of range for {self.n} qubits")

    def apply(self, gate: str, target: int) -> "Circuit":
        """Apply a single-qubit gate by name (X, Y, Z, H, S, T)."""
        self._check(target)
        (a, b), (c, d) = GATES[gate.upper()]
        bit = 1 << target
        for i in range(len(self.state)):
            if not i & bit:
                zero, one = self.state[i], self.state[i | bit]
                self.state[i] = a * zero + b * one
                self.state[i | bit] = c * zero + d * one
        return self

    def cnot(self, control: int, target: int) -> "Circuit":
        """Flip the target qubit wherever the control qubit is 1."""
        self._check(control, target)
        if control == target:
            raise ValueError("control and target must differ")
        c, t = 1 << control, 1 << target
        for i in range(len(self.state)):
            if i & c and not i & t:
                self.state[i], self.state[i | t] = self.state[i | t], self.state[i]
        return self

    def probabilities(self) -> dict[str, float]:
        """Probability of each basis state, written as a bit string |q(n-1)...q0>."""
        return {
            format(i, f"0{self.n}b"): abs(amp) ** 2
            for i, amp in enumerate(self.state)
            if abs(amp) ** 2 > 1e-12
        }

    def measure(self, shots: int = 1024, seed: int | None = None) -> dict[str, int]:
        """Sample the circuit `shots` times without collapsing the stored state."""
        rng = random.Random(seed)
        probs = self.probabilities()
        outcomes = rng.choices(list(probs), weights=list(probs.values()), k=shots)
        return {k: outcomes.count(k) for k in sorted(probs)}
