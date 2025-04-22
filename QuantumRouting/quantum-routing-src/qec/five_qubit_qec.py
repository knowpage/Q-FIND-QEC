from qiskit import *
from qiskit.visualization import plot_histogram
from qiskit.visualization import plot_state_qsphere, plot_bloch_multivector, plot_bloch_vector
from math import pi
from qiskit.quantum_info import DensityMatrix, state_fidelity, partial_trace, random_statevector, Statevector
import numpy as np

from qiskit.circuit.library import MCMT
from qiskit_aer import Aer
from qiskit_aer.noise import amplitude_damping_error


def get_counts_estimate(statevector: Statevector, total_shots) -> dict[str, float]:
    counts = (np.abs(statevector) ** 2) * total_shots
    return {'0': counts[0], '1': counts[1]}


def get_target_qubit_counts(target_qubit, counts: dict[str, int]) -> dict[str, int]:
    res = {'0': 0, '1': 0}
    for key in counts:
        state = key.replace(' ', '')
        res[state[-target_qubit - 1]] += counts[key]

    return res


def get_all_qubits_counts(counts):
    res = dict()
    for num in range(2 ** 5):
        num_str = str(bin(num))[2:]
        res['0'*(5 - len(num_str)) + num_str] = 0
    # res = {str(bin(num))[2:]: 0 for num in range(2**5)}
    for key in counts:
        state = key.replace(' ', '')
        res[state[:5]] += counts[key]

    return res


def calc_fidelity(counts, target, num_shots):
    return (np.sum([np.sqrt(target[key] * counts[key]) for key in target]) / num_shots) ** 2


def init_qubit(_statevector):
    qc = QuantumCircuit(5)
    qc.initialize(_statevector, [0])
    qc.reset([1, 2, 3, 4])
    qc.barrier()

    return qc


def encode(qc_5q,
           # inp1
           ):
    # Encoding
    # qc_5q = QuantumCircuit(5)
    # qc_5q.reset(range(5))

    cz2 = MCMT('cz', 1, 2)

    # if inp1 == '1':
    #     qc_5q.z(1)
    # else:
    #     qc_5q.z(0)

    qc_5q.z(0)

    qc_5q.h(1)
    qc_5q.cx(1, 0)
    # qc_5q.cz(1, 2)
    # qc_5q.cz(1, 4)
    qc_5q.compose(cz2, qubits=[1, 2, 4], inplace=True)

    qc_5q.h(4)
    qc_5q.cx(4, 0)
    # qc_5q.cz(4, 1)
    # qc_5q.cz(4, 3)
    qc_5q.compose(cz2, qubits=[4, 3, 1], inplace=True)

    qc_5q.h(3)
    qc_5q.cx(3, 4)
    # qc_5q.cz(3, 0)
    # qc_5q.cz(3, 2)
    qc_5q.compose(cz2, qubits=[3, 0, 2], inplace=True)

    qc_5q.h(2)
    qc_5q.cx(2, 3)
    # qc_5q.cz(2, 1)
    # qc_5q.cz(2, 4)
    qc_5q.compose(cz2, qubits=[2, 1, 4], inplace=True)

    qc_5q.barrier()
    return qc_5q


def err_gate(n, err: tuple[str, int, float]):
    """
    :param n: total number of qubits
    :param err: tuple (error type, number of qubit errors, ADC param)
    :return: tuple (error gate, qubits targeted to error)
    """
    qc = QuantumCircuit(int(n), name='Error')
    which_qubit = sorted(np.random.choice(range(int(n)), err[1], replace=False))
    # which_qubit = 0
    # print(f'{which_qubit=}')

    if err[0] == 'bit':
        qc.x(which_qubit)

    elif err[0] == 'phase':
        qc.z(which_qubit)

    elif err[0] == 'bit+phase':
        qc.x(which_qubit)
        qc.z(which_qubit)

    elif err[0] == 'ADC':
        adc_err = amplitude_damping_error(err[2])
        adc = adc_err.to_instruction()
        for target in which_qubit:
            qc.append(adc, [target])

    elif err[0] == 'ADC-multiple':
        adc_err = amplitude_damping_error(err[2])
        adc = adc_err.to_instruction()
        qc.append(adc, which_qubit)

    else:
        pass

    err_gate_output = qc.to_instruction()

    return err_gate_output, which_qubit


# Syndrome Detection
def syndrome(qc_5q):
    qc_5q.barrier()
    c_z2 = MCMT('cz', 1, 2)  # gate, no of control, no of targets
    c_x2 = MCMT('cx', 1, 2)

    for i in range(4):
        qc_5q.h(5 + i)

    # qc_5q.cx(5, 2)
    # qc_5q.cx(5, 3)
    qc_5q.compose(c_x2, qubits=[5, 2, 3], inplace=True)
    qc_5q.compose(c_z2, qubits=[5, 1, 4], inplace=True)

    # qc_5q.cx(6, 3)
    # qc_5q.cx(6, 4)
    qc_5q.compose(c_x2, qubits=[6, 3, 4], inplace=True)
    qc_5q.compose(c_z2, qubits=[6, 0, 2], inplace=True)

    # qc_5q.cx(7, 0)
    # qc_5q.cx(7, 4)
    qc_5q.compose(c_x2, qubits=[7, 0, 4], inplace=True)
    qc_5q.compose(c_z2, qubits=[7, 1, 3], inplace=True)

    # qc_5q.cx(8, 0)
    # qc_5q.cx(8, 1)
    qc_5q.compose(c_x2, qubits=[8, 0, 1], inplace=True)
    qc_5q.compose(c_z2, qubits=[8, 2, 4], inplace=True)

    for i in range(4):
        qc_5q.h(5 + i)

    qc_5q.barrier()
    return qc_5q


# Error correction
def error_correction(qc_5q):
    # Error correction
    qc_5q.barrier()
    cx4 = MCMT('cx', 4, 1)
    cz4 = MCMT('cz', 4, 1)
    cy4 = MCMT('cy', 4, 1)

    # x0 - 0100
    qc_5q.x(5)
    qc_5q.x(7)
    qc_5q.x(8)
    qc_5q.compose(cx4, qubits=[5, 6, 7, 8, 3], inplace=True)  # [last arg in list is target]
    qc_5q.x(5)
    qc_5q.x(7)
    qc_5q.x(8)

    # x1 - 1010
    qc_5q.x(6)
    qc_5q.x(8)
    qc_5q.compose(cx4, qubits=[5, 6, 7, 8, 2], inplace=True)
    qc_5q.x(6)
    qc_5q.x(8)

    # x2 - 0101
    qc_5q.x(5)
    qc_5q.x(7)
    qc_5q.compose(cx4, qubits=[5, 6, 7, 8, 1], inplace=True)
    qc_5q.x(5)
    qc_5q.x(7)

    # x3 - 0010
    qc_5q.x(5)
    qc_5q.x(6)
    qc_5q.x(8)
    qc_5q.compose(cx4, qubits=[5, 6, 7, 8, 0], inplace=True)
    qc_5q.x(5)
    qc_5q.x(6)
    qc_5q.x(8)

    # x4 - 1001
    qc_5q.x(6)
    qc_5q.x(7)
    qc_5q.compose(cx4, qubits=[5, 6, 7, 8, 4], inplace=True)
    qc_5q.x(6)
    qc_5q.x(7)

    # z0 - 0011
    qc_5q.x(5)
    qc_5q.x(6)
    qc_5q.compose(cz4, qubits=[5, 6, 7, 8, 3], inplace=True)
    qc_5q.x(5)
    qc_5q.x(6)

    # z1 - 0001
    qc_5q.x(5)
    qc_5q.x(6)
    qc_5q.x(7)
    qc_5q.compose(cz4, qubits=[5, 6, 7, 8, 2], inplace=True)
    qc_5q.x(5)
    qc_5q.x(6)
    qc_5q.x(7)

    # z2 - 1000
    qc_5q.x(6)
    qc_5q.x(7)
    qc_5q.x(8)
    qc_5q.compose(cz4, qubits=[5, 6, 7, 8, 1], inplace=True)
    qc_5q.x(6)
    qc_5q.x(7)
    qc_5q.x(8)

    # z3 - 1100
    qc_5q.x(7)
    qc_5q.x(8)
    qc_5q.compose(cz4, qubits=[5, 6, 7, 8, 0], inplace=True)
    qc_5q.x(7)
    qc_5q.x(8)

    # z4 - 0110
    qc_5q.x(5)
    qc_5q.x(8)
    qc_5q.compose(cz4, qubits=[5, 6, 7, 8, 4], inplace=True)
    qc_5q.x(5)
    qc_5q.x(8)

    # y0 - 0111
    qc_5q.x(5)
    qc_5q.compose(cy4, qubits=[5, 6, 7, 8, 3], inplace=True)
    qc_5q.x(5)

    # y1 - 1011
    qc_5q.x(6)
    qc_5q.compose(cy4, qubits=[5, 6, 7, 8, 2], inplace=True)
    qc_5q.x(6)

    # y2 - 1101
    qc_5q.x(7)
    qc_5q.compose(cy4, qubits=[5, 6, 7, 8, 1], inplace=True)
    qc_5q.x(7)

    # y3 - 1110
    qc_5q.x(8)
    qc_5q.compose(cy4, qubits=[5, 6, 7, 8, 0], inplace=True)
    qc_5q.x(8)

    # y4 - 1111
    qc_5q.compose(cy4, qubits=[5, 6, 7, 8, 4], inplace=True)

    qc_5q.barrier()

    for i in range(4):
        qc_5q.measure(5 + i, i)

    qc_5q.barrier()

    return qc_5q


def decode(qc_5q):
    # decoding
    cz2 = MCMT('cz', 1, 2)

    qc_5q.compose(cz2, qubits=[2, 1, 4], inplace=True)
    qc_5q.cx(2, 3)
    qc_5q.h(2)

    qc_5q.cx(3, 4)
    qc_5q.compose(cz2, qubits=[3, 0, 2], inplace=True)
    qc_5q.h(3)

    qc_5q.cx(4, 0)
    qc_5q.compose(cz2, qubits=[4, 3, 1], inplace=True)
    qc_5q.h(4)

    qc_5q.cx(1, 0)
    qc_5q.compose(cz2, qubits=[1, 2, 4], inplace=True)
    qc_5q.z(0)
    qc_5q.h(1)
    return qc_5q


def no_qec_circuit(init_statevector, error: tuple[str, int, float]):
    qc = init_qubit(init_statevector)
    qc = encode(qc)

    err, which_qubit = err_gate(5, error)

    qc.add_register(QuantumRegister(4, 'auxiliary'))
    qc.add_register(ClassicalRegister(4, 'syndrome'))

    qc.append(err, range(5))

    qc.barrier()

    for i in range(4):
        qc.measure(5 + i, i)

    qc = measure_qubits(qc)

    return qc


def measure_qubits(qc):
    qc.barrier()
    creg = ClassicalRegister(5)
    qc.add_register(creg)
    qc.measure([0, 1, 2, 3, 4], creg)
    return qc


def get_state_qubits(statevector):
    density = DensityMatrix(statevector)
    reduced_density = partial_trace(density, [0, 1, 2, 3, 4])
    return reduced_density.to_statevector()


def func(error: tuple[str, int, float], statevector):
    qc = init_qubit(statevector)
    qc = encode(qc)

    err, which_qubit = err_gate(5, error)

    print(f'{which_qubit=}, {error=}')

    qc.add_register(QuantumRegister(4, 'auxiliary'))
    qc.add_register(ClassicalRegister(4, 'syndrome'))

    qc.append(err, range(5))

    qc = syndrome(qc)
    qc = error_correction(qc)
    qc = decode(qc)
    qc = measure_qubits(qc)

    # qc.draw('mpl')
    # print(qc)

    # adding the transpile step: initial_layout - pick the qubits on a device for computation optimization_level -
    # allows selecting from internal defaults for circuit swap mapping and optimization methods to perform
    qc_trans = transpile(qc, sim)

    job = sim.run(qc_trans, shots=NUM_SHOTS)
    # print(job.job_id())
    # job_monitor(job)  # monitor the status of the ibmq instance
    output = job.result().get_counts()
    # plot_histogram(output)
    return qc_trans, output


# main script for testing this module
if __name__ == '__main__':
    sim = Aer.get_backend("qasm_simulator")
    NUM_SHOTS = 8192
    statevector = random_statevector(2)
    output_all = []
    qc_trans_all = []
    prob_all = []

    error_param = ('ADC', 5, 0.7)

    for _ in range(2):
        qc_trans, output = func(error_param, statevector)
        output_all.append(output)  # list of outputs
        qc_trans_all.append(qc_trans)

    print(f'{statevector=}')
    counts_est = get_counts_estimate(statevector, NUM_SHOTS)
    print(f'{counts_est=}')
    # print(f'{output_all=}')

    output_targets = [get_target_qubit_counts(4, output_all[0]), get_target_qubit_counts(4, output_all[1])]
    output_qubits = [get_all_qubits_counts(output_all[0]), get_all_qubits_counts(output_all[1])]

    print(f'{output_targets=}')
    # print(f'{output_qubits=}')
    print(calc_fidelity(output_targets[0], counts_est, NUM_SHOTS),
          calc_fidelity(output_targets[1], counts_est, NUM_SHOTS))

    empty_qc = no_qec_circuit(statevector, error_param)
    # print(empty_qc)
    empty_qc_trans = transpile(empty_qc, sim)
    job_empty = sim.run(empty_qc_trans, shots=NUM_SHOTS)
    empty_counts = job_empty.result().get_counts()

    # print(f'{empty_counts=}')
    print('empty target counts=', get_target_qubit_counts(4, empty_counts))
    print('empty circuit fidelity=', calc_fidelity(get_target_qubit_counts(4, empty_counts), counts_est, NUM_SHOTS))
