import copy
import os.path
import random
import time

import matplotlib.pyplot as plt
import numpy as np

import output
from routing.hopspf.hopspf import Hspf
from routing.topology.network import Net
from routing.qleap import Qleap
from routing.qpath import Qpath
from routing.topology.vtopology import Vtopo


# fth is used as an independent variable
# single sd
# the data is saved in the txt file under the main folder of the code
# the number of runs count can be customized.

# inputs: topology, source, destination, fidelity threshold, number of requests.
# returns: path set, purified decision set, fidelity set, entanglement consumption set,
#          throughput set, total throughput, pathfinding time.

# algorithm variable settings
# total number of simulations
def SingleSdFth(
                fidelity_file: str,
                output_file: str = os.path.join(output.PATH, 'simulation', 't1_Single_SDPair_vs_Fidelity.txt'),
                topology_nodes_file: str = '',
                topology_edges_file: str = '',
                count: int = 10,
                x: list[float] | np.ndarray = np.arange(0.55, 0.95, 0.05),
                nrof_requests: int = 10000,
                link_capacity: int = 10,
                topology_fidelity_mode: int = 0,
                random_topology: int = 0,
                random_topology_mode: int = 0,
                random_topology_nodes_num: int = 5,
                enable_algs: tuple[int, int, int] = (1, 1, 1),
                alg1_mode: int = 1,
                verbose: bool = True,
                show_plot: bool = True,
                save_output: bool = True
):
    """
    runs the t1 simulation. This is a simulation of the routing algorithms with varying fidelity threshold
on 1 SD pair in a given topology and link fidelity

    :param fidelity_file: relative path to the input/output fidelity graph file (see `topology_fidelity_mode`)
    :param output_file: relative path to the output file
    :param topology_nodes_file: relative path to topology's nodes file.
    Default: 'random_topology_nodes_with_nrof_nodes_{str(random_topology_nodes_num)}.txt'
    :param topology_edges_file: relative path to topology's edges file.
    Default: 'random_topology_edges_with_nrof_nodes_{str(random_topology_nodes_num)}.txt'
    :param count: number of simulation rounds per axis value
    :param x: x-axis values used for plotting
    :param nrof_requests: number of requests from each SD pair
    :param link_capacity: link capacity in each edge
    :param topology_fidelity_mode: to generate (0) or read fidelity from file (1)
    0 also always saves the generated fidelity to `fidelity_file`
    :param random_topology: to generate random topology (1) or read from topology_file (0)
    :param random_topology_mode: to read random topology from file (1) or generate a new topology (0),
    effective only when `random_topology=1`. 1 also always saves the generated topology
    :param random_topology_nodes_num: number of nodes on random topology. no effect when random_topology=0
    :param enable_algs: tuple of 3 integers to enable each algorithm: (hopspf, Q-PATH, Q-LEAP).
    :param alg1_mode: `searchchoice` parameter to Q-PATH. effective when `enable_algs[1] = 1`
    :param verbose: whether to print debug to standard output
    :param show_plot: whether to show plot of expected throughput vs fidelity threshold
    :param save_output: whether to save the output to the output directory
    :return: the relative output file path, or None if save_output is False
    """
    def __print_debug(*args):
        if verbose:
            print(*args)
    """
    count=10
    #模式0代表重新生成，模式1代表读取之前保存的链路保真度数值
    topology_fidelity_modeS=0
    #单S-Dpair的请求connection数量
    nrof_requests=1
    #Alg1的运行模式，BFS搜索为0，k-shortest为1
    alg1_mode=1
    #链路容量设置
    link_capacity=10
    #保真度的范围
    x=np.arange(0.55,0.95,0.05)

    #x=np.arange(0.7,0.75,0.005)
    #本次仿真中启用的对比算法
    
    # 随机拓扑设置，1代表开启
    random_topology = 0
    #0代表每次生成随机的，1代表读取文件中的拓扑
    random_topology_mode=0
    random_topology_nodes_num =5
    """
    enable_Hspf, enable_alg1, enable_alg2 = enable_algs
    start_time = time.time()
    if topology_nodes_file == '':
        topology_nodes_file = os.path.join(output.PATH, 'simulation',
                                           'random_topology_nodes_with_nrof_nodes_' +
                                           str(random_topology_nodes_num) +
                                           '.txt')
    if topology_edges_file == '':
        topology_edges_file = os.path.join(output.PATH, 'simulation',
                                           'random_topology_edges_with_nrof_nodes_' +
                                           str(random_topology_nodes_num) +
                                           '.txt')

    filename = output_file
    __print_debug('result saved in', filename)

    fp = open(filename, 'w') if save_output else None
    # write the data header first
    if save_output:
        output_label = 'fth      '
        if enable_Hspf == 1:
            output_label += ('throughput_hopCount      avgFidelity_hopCount      avepurround_hopCount      '
                             'consumption_hopcount      time_hopCount')
        if enable_alg1 == 1:
            output_label += ('throughput_alg1      avgFidelity_alg1      avepurround_alg1      consumption_alg1      '
                             'time_alg1')
        if enable_alg2 == 1:
            output_label += ('throughput_alg2      avgFidelity_alg2      avepurround_alg2      consumption_alg2      '
                             'time_alg2')
        output_label += '\n'
        # output_label = 'fth    tphopcount    tpalg1    tpalg2    tpalg2k    tpalg2k3    tpalg2k4    tpalg2k5    ' \
        #                    'avefhopcount    avefalg1    avefalg2    avefalg2k    avefalg2k3    avefalg2k4    avefalg2k5    ' \
        #                    'consuhopcount    consualg1    consualg2    consualg2k    consualg2k3    consualg2k4    consualg2k5    ' \
        #                    'timehop    timealg1    timealg2    timealg2k    timealg2k3    timealg2k4    timealg2k5\n'
        fp.write(output_label)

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

    countf = np.zeros(len(x))
    countf1 = np.zeros(len(x))
    countf2 = np.zeros(len(x))

    purroundh = np.zeros(len(x))
    purround1 = np.zeros(len(x))
    purround2 = np.zeros(len(x))

    for i in range(count):
        __print_debug('running ' + str(i) + ' time:', str(time.time() - start_time) + '\n')

        # fp.write(str(i)+'    '+str(sou)+'    '+str(des)+'    ')
        if random_topology == 1:
            # Use randomly generated topology, or read the same topology
            if random_topology_mode == 0:
                # generate random topology
                nodes, edges, positions = create_random_topology(random_topology_nodes_num, 0.5, 1)

                graph_topology_save_name1 = topology_nodes_file
                graph_topology_file1 = open(graph_topology_save_name1, 'w')
                graph_topology_save_name2 = topology_edges_file
                graph_topology_file2 = open(graph_topology_save_name2, 'w')
                for index in range(len(nodes)):
                    graph_topology_file1.write(str(nodes[index]) + '\n')
                for index in range(len(edges)):
                    graph_topology_file2.write(str(edges[index]) + '\n')

            if random_topology_mode == 1:
                nodes = []
                edges0 = []
                # Read existing randomly generated topologies to ensure simulation consistency
                graph_topology_save_name1 = topology_nodes_file
                graph_topology_save_name2 = topology_edges_file
                graph_nodes_file = open(graph_topology_save_name1, 'r')
                graph_edges_file = open(graph_topology_save_name2, 'r')

                # 分别读取节点和边
                for line in graph_nodes_file.readlines():
                    line = line.strip('\n')
                    # line = line.strip('\'')
                    nodes.append(line)
                for line in graph_edges_file.readlines():
                    line = line.strip('\n')
                    line.replace("''", "")
                    edges0.append(line)
                # nodes=graph_nodes_file.readlines()
                # edges=graph_edges_file.readlines
                edges = []
                length = len(edges0) - 1
                for index in range(length):
                    # edges.append((edges0[index]))
                    # edges.append((nodes[j], nodes[i]))
                    # __print_debug(index)
                    # __print_debug(edges0[index])
                    edges.append(eval(edges0[index]))
                # __print_debug(edges)
                # __print_debug(type(edges[1]))
            # 采用随机拓扑
            # nodes, edges, positions = create_random_topology(random_topology_nodes_num, 0.06, 1)
            network = Net().network
            network[0] = nodes
            network[1] = edges
            network = Vtopo().creatbasicvtopo(
                network,
                fidelity_file,
                link_capacity,
                topology_fidelity_mode
            )
            g = Vtopo().creatvtopo(network)

        else:
            # adopt backbone network topology
            network = Net().network
            # __print_debug("test")
            # __print_debug(len(network[0]))
            # __print_debug(len(network[1]))
            network = Vtopo().creatbasicvtopo(
                network,
                fidelity_file,
                link_capacity,
                topology_fidelity_mode
            )
            g = Vtopo().creatvtopo(network)
        # x=np.arange(0.5,1,0.05)
        # 随机产生sd点
        sou = random.randint(0, len(g) - 1)
        des = random.randint(0, len(g) - 1)
        while des == sou:
            des = random.randint(0, len(g) - 1)
        __print_debug('source=', sou, 'des=', des)
        tphspf = []
        yalg1 = []
        yalg2 = []

        for j in range(len(x)):
            __print_debug("fidelity threshold: " + str(x[j]))
            time_0 = time.time()

            if enable_Hspf == 1:
                # path,d,fi,con,th,sumt,times=Hspf().hspf(copy.deepcopy(g),sou,des,x[j],nrof_requests)
                path, d, fi, con, th, sumt, times = Hspf().hspf(copy.deepcopy(g), sou, des, x[j], nrof_requests)
                # __print_debug(path,d,fi,con,th,sumt)
                # if path !=[]:
                # __print_debug(path,d)

                timeh[j] += times
                tmpsf = 0
                tmpsc = 0
                tmpr = 0
                for i in range(len(fi)):
                    tmpsf += fi[i]

                    for c in con[i]:
                        tmpsc += c
                    for r in d[i]:
                        tmpr += r
                if len(fi) > 0:
                    purroundh[j] += tmpr
                    avefhopcount[j] += (tmpsf / len(fi))
                    stphspf[j] += sumt
                    consuhopcount[j] += tmpsc
                    countf[j] += 1

            time_1 = time.time()
            if enable_alg1 == 1:
                path1, d1, fi1, con1, th1, sumt1, times1 = Qpath().alg1(copy.deepcopy(g), sou, des, x[j], nrof_requests,
                                                                        alg1_mode, 3)
                # __print_debug(path1,d1,fi1,con1,th1,sumt1)

                time1[j] += times1
                tmpsf1 = 0
                tmpsc1 = 0
                tmpr1 = 0
                for i in range(len(fi1)):
                    tmpsf1 += fi1[i]
                    for c in con1[i]:
                        tmpsc1 += c
                    for r in d1[i]:
                        tmpr1 += r
                if len(fi1) > 0:
                    purround1[j] += tmpr1
                    avefalg1[j] += (tmpsf1 / len(fi1))
                    stpalg1[j] += sumt1
                    consualg1[j] += tmpsc1
                    countf1[j] += 1
                __print_debug("total alg1 time:", time.time() - time_1)
                __print_debug('alg1 time:', times1)

            time_2 = time.time()
            if enable_alg2 == 1:
                path2, d2, fi2, con2, th2, sumt2, times2 = Qleap().alg2(copy.deepcopy(g), sou, des, x[j], nrof_requests)
                # __print_debug(path2,d2,fi2,con2,th2,sumt2)
                time2[j] += times2
                tmpsf2 = 0
                tmpsc2 = 0
                tmpr2 = 0
                for i in range(len(fi2)):
                    tmpsf2 += fi2[i]
                    for c in con2[i]:
                        tmpsc2 += c
                    for r in d2[i]:
                        tmpr2 += r
                if len(fi2) > 0:
                    purround2[j] += tmpr2
                    avefalg2[j] += (tmpsf2 / len(fi2))
                    stpalg2[j] += sumt2
                    consualg2[j] += tmpsc2
                    countf2[j] += 1
                __print_debug("total alg2 time:", time.time() - time_2)
                __print_debug('alg2 time:', times2)

    # __print_debug(stphspf)
    # __print_debug(stpalg1)
    # __print_debug(stpalg2)

    for i in range(len(x)):

        if countf[i] == 0:
            countf[i] = 1
        stphspf[i] /= count
        avefhopcount[i] /= countf[i]
        if countf1[i] == 0:
            countf1[i] = 1
        stpalg1[i] /= count
        avefalg1[i] /= countf1[i]
        if countf2[i] == 0:
            countf2[i] = 1
        avefalg2[i] /= countf2[i]
        stpalg2[i] /= count
        consuhopcount[i] /= count
        consualg1[i] /= count
        consualg2[i] /= count

        timeh[i] /= count
        time1[i] /= count
        time2[i] /= count

        purroundh[i] /= countf[i]
        purround1[i] /= countf1[i]
        purround2[i] /= countf2[i]

        if save_output:
            output_result = str(round(x[i], 2))
            if enable_Hspf == 1:
                output_result += '    ' + str(stphspf[i]) + '    ' + str(avefhopcount[i]) + '    ' + str(
                    purroundh[i]) + '    ' + str(consuhopcount[i]) + '    ' + str(timeh[i]) + '    '
            if enable_alg1 == 1:
                output_result += '    ' + str(stpalg1[i]) + '    ' + str(avefalg1[i]) + '    ' + str(
                    purround1[i]) + '    ' + str(consualg1[i]) + '    ' + str(time1[i]) + '    '
            if enable_alg2 == 1:
                output_result += '    ' + str(stpalg2[i]) + '    ' + str(avefalg2[i]) + '    ' + str(
                    purround2[i]) + '    ' + str(consualg2[i]) + '    ' + str(time2[i]) + '    '
            output_result += '\n'
            __print_debug(output_result)
        # fp.write(str(x[i])+'    '+str(stphspf[i])+'    '+str(stpalg1[i])+'    '+str(stpalg2[i])+'    '+str(stpalg2k[i])+'    '+str(stpalg2k3[i])+'    '+str(stpalg2k4[i])+'    '+str(stpalg2k5[i])+'    '+str(avefhopcount[i])+'    '+str(avefalg1[i])+'    '+str(avefalg2[i])+'    '+str(avefalg2k[i])+'    '+str(avefalg2k3[i])+'    '+str(avefalg2k4[i])+'    '+str(avefalg2k5[i])+'    '+str(consuhopcount[i])+'    '+str(consualg1[i])+'    '+str(consualg2[i])+'    '+str(consualg2k[i])+'    '+str(consualg2k3[i])+'    '+str(consualg2k4[i])+'    '+str(consualg2k5[i])+'    '+str(timeh[i])+'    '+str(time1[i])+'    '+str(time2[i])+'    '+str(time2k[i])+'    '+str(time2k3[i])+'    '+str(time2k4[i])+'    '+str(time2k5[i])+'\n')
            fp.write(output_result)

    if show_plot:
        fig = plt.figure()
        plt.plot(x, stphspf, color='red', label='HSPF')
        plt.plot(x, stpalg1, color='green', label='Q-PATH')
        plt.plot(x, stpalg2, color='black', label='Q-LEAP')
        plt.title("")
        plt.xlabel('fth')
        plt.ylabel('expect throughput')
        plt.legend()
        plt.show()

    if save_output:
        fp.close()
        return filename
    # __print_debug(countf)


# s1_count = 10  # 运行次数
# s1_x = np.arange(0.55, 0.95, 0.05)  # fth区间
# s1_topology_fidelity_mode = 1  # 模式0代表重新生成，模式1代表读取之前保存的链路保真度数值
# s1_nrof_requests = 50  # 单S-Dpair的请求connection数量
# s1_alg1_mode = 1  # Alg1的运行模式，BFS搜索为0，k-shortest为1
# s1_link_capacity = 50  # 链路容量设置
# s1_random_topology = 0  # 随机拓扑设置，1代表开启
# s1_random_topology_mode = 0  # 0代表每次生成随机的，1代表读取文件中的拓扑
# s1_random_topology_nodes_num = 5  # 随机拓扑节点数量
#
# SingleSdFth(s1_count, s1_x, s1_topology_fidelity_mode, s1_nrof_requests, s1_alg1_mode, s1_link_capacity,
#             s1_random_topology, s1_random_topology_mode, s1_random_topology_nodes_num)
