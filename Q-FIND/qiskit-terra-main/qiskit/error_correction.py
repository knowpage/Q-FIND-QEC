from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, execute, Aer
from qiskit.quantum_info import Operator
from qiskit.quantum_info import state_fidelity, average_gate_fidelity
import math
import random
import time
import numpy as np
import matplotlib.pyplot as plt


def main():
    # Read data
    filename_input = 'graph_fidelity_data_noiseless.txt'
    filename_output1 = 'graph_fidelity_data_noisy_QEC.txt'
    filename_output2 = 'graph_fidelity_data_noisy.txt'
    path_output = "C:\\Users\\83453\\Desktop\\Project\\Fidelity-Guaranteed-Entanglement-Routing-main\\src\\graph_fidelity_data.txt"
    data = np.genfromtxt(filename_input, dtype=float)
    print(data, len(data))

    start = time.perf_counter()
    count_num = len(data)
    aver_err = 0
    aver_fid = 0
    ec_fid = []
    err = []
    loop_time = []
    # Initialize the Quantum Register
    q = QuantumRegister(5, 'q')

    # Initialize the Classical Register
    c = ClassicalRegister(2, 'c')
    for i in range(count_num):
        loop_start = time.time()
        # Create the Quantum Circuit
        qc = QuantumCircuit(q, c)
        qc.h(q[0])
        # Define a 4x4 unitary matrix
        mu = 0.5 # average: this is the parameter to be set to influence the gamma parameter as 0.5
        sigma = 0.1 # variance: this is the parameter to be set
        gamma = random.gauss(mu, sigma)
        print("Gamma = ", gamma)
        msr = math.sqrt(1 - gamma)
        sr = math.sqrt(gamma)
        count = 1000
        UG = [[1, 0, 0, 0],
              [0, msr, sr, 0],
              [0, -sr, msr, 0],
              [0, 0, 0, 1]]
        # Create the operator
        U_op = Operator(UG)

        # Apply the error
        qc.unitary(U_op, [0, 1], label='UG')

        # Apply the encoding gates
        qc.h(q[0])
        qc.cx(q[0], q[1])
        qc.cx(q[0], q[2])
        qc.cx(q[0], q[3])
        qc.cx(q[0], q[4])



        # Apply the error correction
        qc.cx(q[0], q[1])
        qc.cx(q[0], q[2])
        qc.cx(q[0], q[3])
        qc.cx(q[0], q[4])
        qc.h(q[0])
        qc.measure(q[0], c[0])
        qc.measure(q[0], c[1])

        # Execute on the Aer simulator
        simulator = Aer.get_backend('qasm_simulator')
        job = execute(qc, simulator)
        result = job.result()
        counts = result.get_counts()

        print(qc)
        print("State measure: ", counts)
        print("Results: ", result)



        # Suppose these are your expected probabilities for each result
        # (you would need to calculate these based on your initial state)
        expected_prob = [0.5, 0.5]

        # Calculate the experimental probabilities from the counts
        total_counts = sum(counts.values())
        print("Total counts: ", total_counts)
        experimental_probabilities = counts

        # Calculate the fidelity
        exper_prob = ['','']
        exper_count = counts
        exper_count = str(exper_count)
        # prob_00 = exper_count.value()
        # prob_00 = exper_count.dict.values()
        exper_prob[0] = exper_count[7]+exper_count[8]+exper_count[9]
        exper_prob[1] = exper_count[18]+exper_count[19]+exper_count[20]
        # print(exper_prob)
        exper_prob2 = []
        exper_prob2 = [float(x) for x in exper_prob ]
        # exper_prob2 = exper_prob2 / 1024
        # print(exper_prob2, type(exper_prob2))
        for j in range(len(exper_prob2)):
            exper_prob2[j] = exper_prob2[j] / total_counts
        print("Counts probability: ", exper_prob2, type(exper_prob2))

        Fidelity = (math.sqrt(expected_prob[0]) * math.sqrt(exper_prob2[0])) + (math.sqrt(expected_prob[1]) * math.sqrt(exper_prob2[1]))
        Fidelity = Fidelity * Fidelity
        print("Fidelity = ", Fidelity)
        aver_fid += Fidelity
        ec_fid.append((1 - Fidelity))

        # Error probability calculation
        err_prob = err_cal(gamma)
        err.append(err_prob)
        print(err_prob)
        aver_err += err_prob

        loop_end = time.time()
        loop_time.append(loop_end - loop_start)


    aver_err = aver_err / count_num
    aver_fid = aver_fid / count_num

    fp = open(filename_output1, 'w')
    ec_fid = data - ec_fid
    for i in range(len(data)):
        fp.write(str(ec_fid[i]) + '\n')
    fp.close()

    fp = open(filename_output2, 'w')
    err = data - err
    for i in range(len(data)):
        fp.write(str(err[i]) + '\n')
    fp.close()

    end = time.perf_counter()
    print("-------------------------------------------\nProcessing time: ", end - start)
    print("Count: ", count_num, "\nAverage fidelity: ", aver_fid)
    print("Average error probability: ", aver_err)


    plt.scatter(loop_time, err, color='red', s=5)
    plt.xscale('log')
    plt.title("Error probability vs Time")
    plt.xlabel('Time')
    plt.ylabel('Error probability')
    plt.show()
    print(sum(loop_time) / len(data))

def err_cal(gamma):

    nums = []
    mu = 0.5
    sigma = 0.1
    error = 0
    print("Gamma in def = ", gamma)
    msr = math.sqrt(1 - gamma)
    sr = math.sqrt(gamma)

    density_matrix = [[1, 0, 0, 0],
                      [0, msr, sr, 0],
                      [0, -sr, msr, 0],
                      [0, 0, 0, 1]]
    UG = Operator(density_matrix)

    noisiless_qc = QuantumCircuit(2, 2)
    noisiless_qc.h(0)
    oper_noisiless = Operator(noisiless_qc)

    qc = QuantumCircuit(2, 2)
    qc.h(0)
    qc.unitary(UG, [0, 1], label='UG')
    oper_noisy = Operator(qc)
    err_prob = 1 - average_gate_fidelity(oper_noisy, oper_noisiless)
    return err_prob

if __name__ == "__main__":
    main()
