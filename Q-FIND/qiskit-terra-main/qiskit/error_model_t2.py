import numpy as np
import math
import time
import random
from qiskit import transpile, QuantumCircuit
import qiskit.quantum_info as qi
from qiskit.algorithms import BaseStateFidelity
from qiskit.tools.visualization import plot_histogram
from quantum_info import process_fidelity
import matplotlib.pyplot as plt

filename_input = 'graph_fidelity_data_noiseless.txt'
data = np.genfromtxt( filename_input, dtype=float)
print(data, len(data))
filename_output = 'graph_fidelity_data.txt'
path_output = "C:\\Users\\83453\\Desktop\\Project\\Fidelity-Guaranteed-Entanglement-Routing-main\\src\\graph_fidelity_data.txt"

nums = []
mu = 0.5
sigma = 0.1
error = 0
count = 1
fi_noi = []
start = time.perf_counter()
for i in range (len(data)):
    no_circ = QuantumCircuit(2, 2)

    qc = QuantumCircuit(2, 2)
    qc.h(0)
    # qc.cx(0, 1)
    # qc.measure([0, 1], [0, 1])
    print(qc)


    CX = qi.Operator([[1, 0, 0, 0],
                         [0, 0, 0, 1],
                         [0, 0, 1, 0],
                         [0, 1, 0, 0]])

    gamma=random.gauss(mu,sigma)
    msr = math.sqrt(1-gamma)
    sr = math.sqrt(gamma)

    UG = [[1, 0, 0, 0],
            [0, msr, sr, 0],
            [0, -sr, msr, 0],
            [0, 0, 0, 1]]
    UG = qi.Operator(UG)
    no_circ.h(0)
    no_circ.unitary(UG, [0, 1], label='UG')
    # no_circ.measure([0, 1], [0, 1])
    print(no_circ)
    # F = process_fidelity(0, 1)
    unitary = qi.Operator(no_circ)
    BG = qi.Operator(qc)

    F = qi.average_gate_fidelity(BG, unitary)

    error_p = 1 - F
    nums.append(error_p)
    error += error_p
    # print(data[i])
# error = error / count
error = error / len(data)


plt.hist(nums, bins = 200)
plt.show()

fi_noi = data - nums

fp = open(filename_output, 'w')

for i in range(len(data)):
    fp.write(str(fi_noi[i])+'\n')
fp.close()
end = time.perf_counter()
print(fi_noi)
print('Average error probability: ',error)
print('Time: ', end-start)
# ----------------------------------------
# n_qubits = 4
# circ = QuantumCircuit(n_qubits)
#
# circ.h(0)
# for qubit in range(n_qubits - 1):
#     circ.cx(qubit, qubit + 1)
# circ.measure_all()
# print(circ)
