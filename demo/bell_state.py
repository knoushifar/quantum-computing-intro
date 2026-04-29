from qiskit import QuantumCircuit
from qiskit_aer import Aer
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

# Create a 2-qubit quantum circuit
qc = QuantumCircuit(2, 2)

# Step 1: Apply Hadamard gate to qubit 0 (creates superposition)
qc.h(0)

# Step 2: Apply CNOT gate (entangles qubit 0 and 1)
qc.cx(0, 1)

# Step 3: Measure both qubits
qc.measure([0, 1], [0, 1])

# Run simulation
simulator = Aer.get_backend('aer_simulator')
job = simulator.run(qc, shots=1000)
result = job.result()
counts = result.get_counts()

# Print results
print("Measurement Results:", counts)

# Plot histogram
plot_histogram(counts)
plt.show()from qiskit import QuantumCircuit
from qiskit_aer import Aer
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

# Create a 2-qubit quantum circuit
qc = QuantumCircuit(2, 2)

# Step 1: Apply Hadamard gate to qubit 0 (creates superposition)
qc.h(0)

# Step 2: Apply CNOT gate (entangles qubit 0 and 1)
qc.cx(0, 1)

# Step 3: Measure both qubits
qc.measure([0, 1], [0, 1])

# Run simulation
simulator = Aer.get_backend('aer_simulator')
job = simulator.run(qc, shots=1000)
result = job.result()
counts = result.get_counts()

# Print results
print("Measurement Results:", counts)

# Plot histogram
plot_histogram(counts)
plt.show()