from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, execute, Aer
from qiskit.quantum_info import state_fidelity, Statevector
from qiskit.quantum_info.operators import Operator

# Define a 4x4 unitary matrix
U = [[0.5, 0.5, 0.5, 0.5],
     [0.5, -0.5, 0.5, -0.5],
     [0.5, -0.5, -0.5, 0.5],
     [0.5, 0.5, -0.5, -0.5]]

# Create the operator
U_op = Operator(U)

# Initialize the Quantum Register
q = QuantumRegister(9, 'q')
c = ClassicalRegister(9, 'c')

# Create the Quantum Circuit
qc = QuantumCircuit(q, c)

# Apply the encoding gates
qc.cx(q[0], q[3])
qc.cx(q[0], q[6])
qc.h(q[0])
qc.h(q[3])
qc.h(q[6])
qc.cx(q[0], q[1])
qc.cx(q[0], q[2])
qc.cx(q[3], q[4])
qc.cx(q[3], q[5])
qc.cx(q[6], q[7])
qc.cx(q[6], q[8])

# Initialize the state vector simulator
simulator = Aer.get_backend('statevector_simulator')

# Execute the circuit on the state vector simulator
before_statevector = Statevector.from_instruction(qc)

# Apply the error
qc.unitary(U_op, [0, 1], label='U')
# qc.x(q[0])

# Apply the Shor error correction
qc.cx(q[0], q[1])
qc.cx(q[0], q[2])
qc.cx(q[3], q[4])
qc.cx(q[3], q[5])
qc.cx(q[6], q[7])
qc.cx(q[6], q[8])
qc.ccx(q[1], q[2], q[0])
qc.ccx(q[4], q[5], q[3])
qc.ccx(q[7], q[8], q[6])
qc.h(q[0])
qc.h(q[3])
qc.h(q[6])
qc.cx(q[0], q[3])
qc.cx(q[0], q[6])
qc.ccx(q[3], q[6], q[0])

# Execute the circuit on the state vector simulator
after_statevector = Statevector.from_instruction(qc)

# Calculate the fidelity
fidelity = state_fidelity(before_statevector, after_statevector)

print('Fidelity:', fidelity)
