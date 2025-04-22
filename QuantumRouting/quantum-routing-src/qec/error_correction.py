import math
import random
import time

import matplotlib.pyplot as plt
import numpy as np
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit.quantum_info import Operator, average_gate_fidelity, random_statevector
from qiskit_aer import Aer
from qiskit_aer.noise import amplitude_damping_error

from qec.five_qubit_qec import init_qubit, encode, err_gate, syndrome, error_correction, decode, measure_qubits, \
    get_target_qubit_counts, get_counts_estimate, calc_fidelity


def __create_qc(initial_state, gamma):  # function to create QC with QEC
    # Initialize the Quantum Circuit
    qc = init_qubit(initial_state)

    # Add encoding part
    qc = encode(qc)

    # Configure error parameters
    # (Error mode, number of randomly chosen qubits to have errors, ADC parameter)
    error = ('ADC', 5, gamma)

    # Get error gate
    err, _ = err_gate(5, error)

    # Append error gate
    qc.append(err, range(5))

    # Initialize registers for ancilla qubits
    qc.add_register(QuantumRegister(4, 'auxiliary'))
    qc.add_register(ClassicalRegister(4, 'syndrome'))

    perf_ctr = time.perf_counter()
    # Add syndrome detection part
    qc = syndrome(qc)

    # Add error correction part
    qc = error_correction(qc)

    # Add decoding part
    qc = decode(qc)

    # Measure our qubits including data qubits and QEC qubits
    qc = measure_qubits(qc)

    return qc


def gen_qec_fidelity(filename_input: str,
                     filename_output1: str,
                     filename_output2: str,
                     num_shots: int = 1024,
                     verbose: bool = True,
                     show_err_plot: bool = True,
                     save_output: bool = True):
    """
    generates QEC+noisy and noisy graph fidelity data from an input noiseless graph fidelity data
    it is supposed to receive the input as an array, but since the noiseless graph fidelity generation code
    is not present, it will receive input as the filename to read, for now.

    :param filename_input: the input noiseless graph fidelity data
    :param filename_output1: the target file to save noisy + QEC graph fidelity data, unused if `save_output` is False
    :param filename_output2: the target file to save noisy graph fidelity data, unused if `save_output` is False
    :param num_shots:
    :param verbose: True to print errors to the standard output console
    :param show_err_plot: True to show error plot
    :param save_output: True to save outputs
    :return: a tuple of two arrays: noisy and QEC+noisy graph fidelity data
    """

    def __print_debug(*args):
        if verbose:
            print(*args)

    # Read data
    # input_path = os.path.join(input.PATH, 'graph_fidelity', filename_input)
    # output_path1 = os.path.join(output.PATH, 'graph_fidelity', filename_output1)
    # output_path2 = os.path.join(output.PATH, 'graph_fidelity', filename_output2)
    # path_output = ("C:\\Users\\83453\\Desktop\\Project\\Fidelity-Guaranteed-Entanglement-Routing-main\\src"
    #                "\\graph_fidelity_data.txt")
    data = np.genfromtxt(filename_input, dtype=float)
    __print_debug(data, len(data))

    start = time.perf_counter()
    count_num = len(data)
    avg_err = 0
    avg_fid = 0
    qec_err = []
    err = []
    loop_time = []
    simulator = Aer.get_backend('qasm_simulator')
    __print_debug(__create_qc([0, 1], 0))  # print QC used to run QEC

    for _ in range(count_num):
        loop_start = time.time()

        # Random initial data qubit's quantum state
        initial_state = random_statevector(2)
        __print_debug(f'{initial_state=}')

        # ## TODO: this random variable does not depend on distance, which it should
        mu = 0.5  # mean: this is the parameter to be set to influence the gamma parameter as 0.5
        sigma = 0.1  # variance: this is the parameter to be set
        gamma = random.gauss(mu, sigma)
        __print_debug("Gamma = ", gamma)

        qc = __create_qc(initial_state, gamma)

        perf_ctr = time.perf_counter()
        # Execute on the Aer simulator
        transpiled_circuit = transpile(qc, simulator)
        __print_debug('time transpile:', time.perf_counter() - perf_ctr)
        perf_ctr = time.perf_counter()
        job = simulator.run(transpiled_circuit, shots=num_shots)
        __print_debug('time sim:', time.perf_counter() - perf_ctr)
        result = job.result()
        counts = result.get_counts()

        # print(qc)
        # __print_debug("State measure:", counts)
        # __print_debug("Results:", result)

        # Expected count for each result
        expected_counts = get_counts_estimate(initial_state, num_shots)
        __print_debug("expected_counts:", expected_counts)

        # extract relevant result counts from simulation
        # which is `qubits[0]`, which is the 4th qubit in the counts
        exper_count = get_target_qubit_counts(4, counts)

        __print_debug("Counts: ", exper_count, type(exper_count))

        # ## TODO: this fidelity formula is classical based, could be changed to quantum based
        # fidelity = np.sum([np.sqrt(expected_prob[key] * exper_prob[key]) for key in expected_prob.keys()])
        fidelity = calc_fidelity(exper_count, expected_counts, num_shots)

        # fidelity = (math.sqrt(expected_prob[0]) * math.sqrt(exper_prob2[0])) + (
        #         math.sqrt(expected_prob[1]) * math.sqrt(exper_prob2[1]))
        # fidelity = fidelity * fidelity
        __print_debug("Fidelity = ", fidelity)

        avg_fid += fidelity
        qec_err.append((1 - fidelity))

        # Error probability calculation
        err_prob = err_cal(gamma, verbose=verbose)
        err.append(err_prob)
        __print_debug('err_prob =', err_prob)
        avg_err += err_prob

        loop_end = time.time()
        loop_time.append(loop_end - loop_start)

    avg_err = avg_err / count_num
    avg_fid = avg_fid / count_num

    qec_fid = data - qec_err
    noisy_fid = data - err

    if save_output:
        with open(filename_output1, 'w') as fp:
            for i in range(len(data)):
                fp.write(str(qec_fid[i]) + '\n')

        with open(filename_output2, 'w') as fp:
            for i in range(len(data)):
                fp.write(str(noisy_fid[i]) + '\n')

    end = time.perf_counter()
    __print_debug("-------------------------------------------\nProcessing time: ", end - start)
    __print_debug("Count: ", count_num, "\nAverage fidelity: ", avg_fid)
    __print_debug("Average error probability: ", avg_err)

    if show_err_plot:
        plt.scatter(loop_time, noisy_fid, color='red', s=5)
        plt.xscale('log')
        plt.title("Error probability vs Time")
        plt.xlabel('Time')
        plt.ylabel('Error probability')
        plt.show()

    __print_debug(sum(loop_time) / len(data))

    return noisy_fid, qec_fid


def err_cal(gamma: float,
            verbose: bool = True):
    print("Gamma in def = ", gamma) if verbose else None

    err_prob = 1 - average_gate_fidelity(amplitude_damping_error(gamma).to_quantumchannel())

    return err_prob
