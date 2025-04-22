# from qiskit import QuantumCircuit
# from qiskit_aer import AerSimulator
# from qiskit.providers.fake_provider import  FakeVigo
# from qiskit.quantum_info import state_fidelity
# from qiskit import Aer, transpile
# import quantum_info as qi
# from qiskit.quantum_info import StabilizerState, Pauli
# import math
#
# aer_sim = AerSimulator
# vigo = FakeVigo
#
# qc = QuantumCircuit(2)
# qc.h(0)
# qc.cx(0, 1)
#
# gamma = 0.5
# msr = math.sqrt(1-gamma)
# sr = math.sqrt(gamma)
# density_matrix = [[1, 0, 0, 0],
#                     [0, msr, sr, 0],
#                     [0, -sr, msr, 0],
#                     [0, 0, 0, 1]]
# density_matrix = qi.Operator(density_matrix)
#
# # qc.unitary(density_matrix, [0, 1], label='UG')
# qc.save_density_matrix()
# print(qc.save_density_matrix())
#
# simulator = Aer.get_backend('aer_simulator')
# qc = transpile(qc, simulator)
#
# # perfect_result = aer_sim.run(qc).result().data()['density_matrix']
# # noisy_result = vigo.run(qc)
# # noisy_result = StabilizerState(qc)
# #
# # state_fidelity(perfect_result, noisy_result)
# qc_per = QuantumCircuit(2)
# qc_per.h(0)
# qc_per.cx(0, 1)
# print(qc_per)
# # perfect_result = StabilizerState(qc_per)
# # state_fidelity(perfect_result, noisy_result)

import math
import random

import numpy as np
import qiskit.quantum_info as qi
import qiskit_aer
from qiskit import QuantumCircuit, transpile
from qiskit_aer import Aer
from qiskit.quantum_info import state_fidelity

mu = 0.5
sigma = 0.1
gamma = random.gauss(mu, sigma)
msr = math.sqrt(1 - gamma)
sr = math.sqrt(gamma)
density_matrix = np.array([[1, 0, 0, 0],
                  [0, msr, sr, 0],
                  [0, -sr, msr, 0],
                  [0, 0, 0, 1]])
density_matrix = qi.Operator(density_matrix)

# Initialize Quantum Circuit
qc1 = QuantumCircuit(2)

# Apply some gates
qc1.h(0)
# qc1.cx(0, 1)
qc1.unitary(density_matrix, [0, 1], label='UG')
print(qc1)
# Get the statevector of the final state of the quantum circuit
simulator: qiskit_aer.StatevectorSimulator = Aer.get_backend('statevector_simulator')
transpiled_qc = transpile(qc1, simulator)
result = simulator.run(transpiled_qc).result()
statevector1 = result.get_statevector(qc1)

# Initialize another Quantum Circuit
qc2 = QuantumCircuit(2)

# # Apply some different gates
# qc2.x(1)
qc2.h(0)
# qc2.cx(0, 1)
print(qc2)

# Get the statevector of the final state of the second quantum circuit
transpiled_qc2 = transpile(qc2, simulator)
result = simulator.run(transpiled_qc2).result()
statevector2 = result.get_statevector(qc2)

# Compute and print the fidelity
fidelity = state_fidelity(statevector1, statevector2)
print('Fidelity:', fidelity)
