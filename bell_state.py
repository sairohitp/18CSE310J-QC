"""Build the Bell state (|00> + |11>) / sqrt(2) and measure it 1000 times."""
from qsim import Circuit

bell = Circuit(2).apply("H", 0).cnot(0, 1)
print("Probabilities:", {k: round(v, 3) for k, v in bell.probabilities().items()})
print("1000 shots:  ", bell.measure(shots=1000, seed=7))
