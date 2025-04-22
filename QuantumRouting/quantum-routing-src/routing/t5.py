import copy
import os
import random
import time

import matplotlib.pyplot as plt
import numpy as np

import output
from routing.hopspf import Mhopspf
from routing.qleap import MQleap
from routing.qpath import MQpath
from routing.topology.network import Net
from routing.topology.vtopology import Vtopo


# the independent variable is the number of sd

# algorithm variable settings
# total number of simulations
def Sd(
        fidelity_file: str,
        output_file: str = os.path.join(output.PATH, 'simulation', 't5_Multiple_SDPairs_vs_nrof_SDPairs.txt'),
        sd_pair_save_name: str = os.path.join(output.PATH, 'simulation', 'SD_Pair_save_data.txt'),
        count: int = 1,
        x: list[int] | np.ndarray = np.arange(19, 20),
        topology_fidelity_mode: int = 1,
        fth: float = 0.7,
        sumreq: int = 100,
        link_capacity: int = 50,
        read_mode: int = 0,
        alpha: int = 0,
        beta: int = 1,
        pathselect: int = 0,
        enable_algs: tuple[int, int, int] = (1, 1, 1),
        verbose: bool = True,
        show_plot: bool = True,
        save_output: bool = True
):
    """
    runs the t5 simulation. This is a simulation of the routing algorithms with varying number of SD pairs on
the backbone network topology with the specified request fidelity threshold and link capacity.

    NOTE: Random topology generation mode is not implemented in this simulation

    :param fidelity_file: relative path to the input/output fidelity graph file (see `topology_fidelity_mode`)
    :param output_file: relative path to the output file
    :param sd_pair_save_name: relative path to input, output file for the random sd pairs choosing (see `read_mode`)
    :param count: number of simulation rounds per axis value
    :param x: x-axis values used for plotting
    :param topology_fidelity_mode:  to generate (0) or read fidelity from file (1)
    0 also always saves the generated fidelity to `fidelity_file`
    :param fth: fidelity threshold in each request
    :param sumreq: sum of number of requests
    :param link_capacity: link capacity in each edge
    :param read_mode: whether to read SD pairs from `sd_pair_record_save_name` (1)
    or generate SD pairs and save them to `sd_pair_record_save_name` (0)
    :param alpha: alpha parameter for path selection
    :param beta: alpha parameter for path selection
    :param pathselect: `pathselect` argument for Q-PATH and Q-LEAP for multiple SD
    :param enable_algs: tuple of 3 integers to enable each algorithm: (hopspf, Q-PATH, Q-LEAP).
    :param verbose: whether to print debug to standard output
    :param show_plot: whether to show plot of expected throughput vs fidelity threshold
    :param save_output: whether to save the output to the output directory
    :return: the relative output file path, or None if save_output is False
    """
    def __print_debug(*args):
        if verbose:
            print(*args)
    """
    count=1
    #Mode 0 represents regeneration, and mode 1 represents reading the previously saved link fidelity value.
    topology_fidelity_mode=1
    #end to end fidelity threshold
    fth = 0.7
    #总请求连接数量
    sumreq = 100
    #链路容量设置
    link_capacity=50
    #S-D pair的读写模式设置
    save_mode = 1 #保存此次随机生成的S-0 Pair
    read_mode = 0 #读取之前随机生成的S-D Pair
    SD_Pair_file_name = 'SD_Pair_save_data.txt' #保存的文件名
    #S-D pair 请求数量
    x=np.arange(19,20)
    """

    SD_Pair_file_name = sd_pair_save_name  # saved file name
    start_time = time.time()
    filename = output_file
    enable_Hspf, enable_alg1, enable_alg2 = enable_algs

    fp = open(filename, 'w') if save_output else None
    if save_output:
        fp.write(
            'fth    tphopcount    tpalg1    tpalg2    avefhopcount    avefalg1    avefalg2    consuhopcount    '
            'consualg1    consualg2    timehop    timealg1    timealg2\n')

    stphspf = np.zeros(len(x))
    stpalg1 = np.zeros(len(x))
    stpalg2 = np.zeros(len(x))

    avefhopcount = np.zeros(len(x))
    avefalg1 = np.zeros(len(x))
    avefalg2 = np.zeros(len(x))

    consuhopcount = np.zeros(len(x))
    consualg1 = np.zeros(len(x))
    consualg2 = np.zeros(len(x))

    timeh = np.zeros(len(x))
    time1 = np.zeros(len(x))
    time2 = np.zeros(len(x))

    for i in range(count):
        __print_debug('running ' + str(i) + ' time:', str(time.time() - start_time) + '\n')

        network = Net().network
        network = Vtopo().creatbasicvtopo(network, fidelity_file, link_capacity, topology_fidelity_mode)
        g = Vtopo().creatvtopo(network)

        for j in range(len(x)):
            __print_debug('sdnum=', x[j])
            tmpsdset = []
            sdset = []
            reqset = []
            sdnum = x[j]
            fiset = [fth] * sdnum

            # Save the generated random SD Pair for performance comparison
            if read_mode == 1:
                # Read the value of the existing random S-D Pair to ensure the consistency of the simulation
                SD_Pair_save_name = SD_Pair_file_name
                SD_Pair_save_file = open(SD_Pair_save_name, 'w')
                for index in range(len(open(SD_Pair_save_name, 'w').readlines())):
                    tmpsdset.append(int(SD_Pair_save_file.readline()))
            # If you don’t read it, just randomly generate S-D Pair.
            else:
                while len(tmpsdset) < (sdnum * 2):
                    t = random.randint(0, 38)
                    if t not in tmpsdset:
                        tmpsdset.append(t)

            if save_output:
                SD_Pair_save_name = SD_Pair_file_name
                SD_Pair_save_file = open(SD_Pair_save_name, 'w')
                for index in range(len(tmpsdset)):
                    SD_Pair_save_file.write(str(tmpsdset[index]) + '\n')
                SD_Pair_save_file.close()
                __print_debug('save successfully! \n')

            for num in range(sdnum):
                sdset.append(tuple([tmpsdset[2 * num], tmpsdset[2 * num + 1]]))
                reqset.append(sumreq // sdnum)


            # hops spf
            if enable_Hspf:
                time_0 = time.time()
                path, th, fi, d, con, sumt = Mhopspf().alg5(copy.deepcopy(g), sdset, fiset, reqset, alpha, beta)
                __print_debug('time of alg5 :', time.time() - time_0, '\n')
                timeh[j] += time.time() - time_0
                tmpsf = 0
                tmpsc = 0
                tmp_count = 0
                for a in range(len(con)):  # Calculate the total consumption of entanglement number, calculate the total f
                    for b in range(len(con[a])):
                        for c in con[a][b]:
                            tmpsc += c
                        if fi[a][b] > 0:
                            tmp_count += 1
                            tmpsf += fi[a][b]
                # calculate the average f
                if tmp_count > 0:
                    tmpsf = tmpsf / tmp_count
                if tmpsf > 0:
                    stphspf[j] += sumt
                    consuhopcount[j] += tmpsc
                    avefhopcount[j] += tmpsf

            # Qpath
            if enable_alg1:
                time_1 = time.time()
                path1, th1, fi1, d1, con1, sumt1 = MQpath().alg4(
                    copy.deepcopy(g),sdset, fiset, reqset, alpha, beta, pathselect
                )
                __print_debug('time of alg4 :', time.time() - time_1, '\n')
                time1[j] += time.time() - time_1
                tmpsf1 = 0
                tmpsc1 = 0
                tmp_count = 0
                for a in range(len(con1)):  # Calculate the total consumption of entanglement number, calculate the total f
                    for b in range(len(con1[a])):
                        for c in con1[a][b]:
                            tmpsc1 += c
                        if fi1[a][b] > 0:
                            tmp_count += 1
                            tmpsf1 += fi1[a][b]
                # calculate the average f
                if tmp_count > 0:
                    tmpsf1 = tmpsf1 / tmp_count
                if tmpsf1 > 0:
                    stpalg1[j] += sumt1
                    consualg1[j] += tmpsc1
                    avefalg1[j] += tmpsf1

            # Qleap
            if enable_alg2:
                time_2 = time.time()
                path2, th2, fi2, d2, con2, sumt2 = MQleap().alg3(
                    copy.deepcopy(g), sdset, fiset, reqset, alpha, beta, pathselect
                )
                __print_debug('time of alg3 :', time.time() - time_2, '\n')
                time2[j] += time.time() - time_2
                tmpsf2 = 0
                tmpsc2 = 0
                tmp_count = 0
                for a in range(len(con2)):  # Calculate the total consumption of entanglement number and the total fi
                    for b in range(len(con2[a])):
                        for c in con2[a][b]:
                            tmpsc2 += c
                        if fi2[a][b] > 0:
                            tmp_count += 1
                            tmpsf2 += fi2[a][b]
                # calculate the average f
                if tmp_count > 0:
                    tmpsf2 = tmpsf2 / tmp_count
                if tmpsf2 > 0:
                    stpalg2[j] += sumt2
                    consualg2[j] += tmpsc2
                    avefalg2[j] += tmpsf2

    for i in range(len(x)):
        stphspf[i] /= count
        stpalg1[i] /= count
        stpalg2[i] /= count
        avefhopcount[i] /= count
        avefalg1[i] /= count
        avefalg2[i] /= count
        consuhopcount[i] /= count
        consualg1[i] /= count
        consualg2[i] /= count
        if save_output:
            fp.write(
                str(x[i]) + '    ' + str(stphspf[i]) + '    ' + str(stpalg1[i]) + '    ' + str(stpalg2[i]) + '    ' + str(
                    avefhopcount[i]) + '    ' + str(avefalg1[i]) + '    ' + str(avefalg2[i]) + '    ' + str(
                    consuhopcount[i]) + '    ' + str(consualg1[i]) + '    ' + str(consualg2[i]) + '    ' + str(
                    timeh[i]) + '    ' + str(time1[i]) + '    ' + str(time2[i]) + '\n')

    if show_plot:
        fig = plt.figure()
        plt.plot(x, stphspf, color='red', label='HSPF')
        plt.plot(x, stpalg1, color='green', label='Q-PATH')
        plt.plot(x, stpalg2, color='black', label='Q-LEAP')
        plt.title("")
        plt.xlabel('c')
        plt.ylabel('expect throughput')
        plt.legend()
        plt.show()

    if save_output:
        fp.close()
        return filename

