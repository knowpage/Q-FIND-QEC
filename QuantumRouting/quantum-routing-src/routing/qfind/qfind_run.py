import copy
import os.path
import random
import time
from datetime import datetime

import matplotlib.pyplot as plt
import numpy as np

from routing.path.Distcal import calc_average_distance
from routing.hopspf import Hspf
from routing.path.pathf import Pathf
from routing.qfind import Qfind
from routing.spfsearch import Spfsearch
from routing.topology.network import Net
from routing.topology.updatetopo import Udtp
from routing.topology.vtopology import Vtopo
import csv


# fth is used as the independent variable, single sd
# the data is saved in the txt file under the main folder of the code,
# and the number of runs count can be customized.

# The inputs to the algorithm are topology, source, destination, fidelity threshold, and number of requests.
# The return values of the algorithm are: path set, purified decision set, fidelity set, entanglement consumption set,
# throughput set, total throughput, and pathfinding time.

# algorithm variable settings
# total number of simulations
def run_qfind(
        fidelity_file: str,
        output_dir: str,
        topology_nodes_file: str = None,
        topology_edges_file: str = None,
        count: int = 10,
        x: list | np.ndarray = (0.55, 0.6, 0.65, 0.7, 0.75, 0.8, 0.85, 0.9, 0.95),
        nrof_requests: int = 50,
        hops: int = 6,
        # alg1_mode: int = 1,
        link_capacity: int = 50,
        topology_fidelity_mode: int = 1,
        random_topology: int = 0,
        random_topology_mode: int = 0,
        random_topology_nodes_num: int = 15,
        enable_algs: tuple[int, int, int] = (1, 0, 1),
        verbose: bool = True,
        show_plot: bool = True,
        save_output: bool = True
):
    """
    runs the qfind running algorithm
    :param fidelity_file: relative path to the input/output fidelity graph file (see `topology_fidelity_mode`)
    :param output_dir: relative path to the output directory
    :param topology_nodes_file: relative path to topology's nodes file.
    Default: 'random_topology_nodes_with_nrof_nodes_{str(random_topology_nodes_num)}.txt'
    :param topology_edges_file: relative path to topology's edges file.
    Default: 'random_topology_edges_with_nrof_nodes_{str(random_topology_nodes_num)}.txt'
    :param count: number of simulation rounds per axis value
    :param x: x-axis values used for plotting
    :param nrof_requests: number of requests from each SD pair
    :param hops: number of hops distance from source to destination node
    :param link_capacity: link capacity in each edge
    :param topology_fidelity_mode: to generate (0) or read fidelity from file (1)
    0 also saves the generated fidelity to `fidelity_file`
    :param random_topology: to generate random topology (1) or read from topology_file (0)
    :param random_topology_mode: to read random topology from file (1) or generate a new topology (0)
    :param random_topology_nodes_num: number of nodes on random topology. no effect when random_topology=0
    :param enable_algs: tuple of 3 integers to enable each algorithm: (hopspf, Q-PATH, Q-FIND/Q-LEAP).
    Note: Q-PATH is commented out for some reason, and Q-LEAP and Q-FIND is enabled together since they are dependent
    :param verbose: whether to print debug to standard output
    :param show_plot: whether to show plot of expected throughput vs fidelity threshold
    :param save_output: whether to save the output to the output directory
    :return: the relative output file path, or None if save_output is False
    """

    def __print_debug(*args):
        if verbose:
            print(*args)

    pud_count = np.zeros(len(x))
    pud_count0 = np.zeros(len(x))
    throughput = np.zeros(len(x))
    n_ex = np.zeros(len(x))
    time_ori = np.zeros(len(x))
    time_new = np.zeros(len(x))
    num_hop = np.zeros(len(x))
    fi_ori = 0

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
    if topology_nodes_file is None:
        topology_nodes_file = 'random_topology_nodes_with_nrof_nodes_' + str(random_topology_nodes_num) + '.txt'
    if topology_edges_file is None:
        topology_edges_file = 'random_topology_edges_with_nrof_nodes_' + str(random_topology_nodes_num) + '.txt'

    filename = os.path.join(output_dir, 'Single_SDPair_vs_Fidelity.txt')
    fp = open(filename, 'w') if save_output else None
    if save_output:
        __print_debug('result saved in ' + filename)
        # write the data header first
        output_label = 'fth      '
        if enable_Hspf == 1:
            output_label += 'throughput_hopCount      avgFidelity_hopCount      avepurround_hopCount      consumption_hopcount      time_hopCount      '
        if enable_alg1 == 1:
            output_label += 'throughput_alg1      avgFidelity_alg1      avepurround_alg1      consumption_alg1      time_alg1      '
        if enable_alg2 == 1:
            output_label += 'throughput_alg2      avgFidelity_alg2      avepurround_alg2      consumption_alg2      time_alg2'
        output_label += '\n'
        # output_label = 'fth    tphopcount    tpalg1    tpalg2    tpalg2k    tpalg2k3    tpalg2k4    tpalg2k5    ' \
        #                    'avefhopcount    avefalg1    avefalg2    avefalg2k    avefalg2k3    avefalg2k4    avefalg2k5    ' \
        #                    'consuhopcount    consualg1    consualg2    consualg2k    consualg2k3    consualg2k4    consualg2k5    ' \
        #                    'timehop    timealg1    timealg2    timealg2k    timealg2k3    timealg2k4    timealg2k5\n'
        fp.write(output_label)

    stphspf = [0] * len(x)
    stpalg1 = [0] * len(x)
    stpalg2 = [0] * len(x)

    avefhopcount = [0] * len(x)
    avefalg1 = [0] * len(x)
    avefalg2 = [0] * len(x)

    consuhopcount = [0] * len(x)
    consualg1 = [0] * len(x)
    consualg2 = [0] * len(x)

    timeh = [0] * len(x)
    time1 = [0] * len(x)
    time2 = [0] * len(x)

    countf = [0] * len(x)
    countf1 = [0] * len(x)
    countf2 = [0] * len(x)

    purroundh = [0] * len(x)
    purround1 = [0] * len(x)
    purround2 = [0] * len(x)

    def create_random_topology(random_topology_nodes_num, param, param1):
        pass

    for i in range(count):
        __print_debug('running ' + str(i) + ' time:', str(time.time() - start_time) + '\n')

        # fp.write(str(i)+'    '+str(sou)+'    '+str(des)+'    ')
        if random_topology == 1:
            # Use randomly generated topology, or read the same topology
            # ## TODO: this part does not work due to the lack of `create_random_topology` function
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

                # read nodes and edges separately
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
            # use random topology
            # nodes, edges, positions = create_random_topology(random_topology_nodes_num, 0.06, 1)
            network = Net().network
            network[0] = nodes
            network[1] = edges
            network = Vtopo().creatbasicvtopo(
                network,
                file_name=fidelity_file,
                c=link_capacity,
                mode=topology_fidelity_mode
            )
            g = Vtopo().creatvtopo(network)

        else:
            # adopt backbone network topology. can change to US network here
            network = Net().network
            # __print_debug("test")
            # __print_debug(len(network[0]))
            # __print_debug(len(network[1]))
            network = Vtopo().creatbasicvtopo(
                network,
                file_name=fidelity_file,
                c=link_capacity,
                mode=topology_fidelity_mode  # change input graph fidelity file here
            )
            g = Vtopo().creatvtopo(network)
        # x=np.arange(0.5,1,0.05)
        # randomly generate sd points
        sou = random.randint(0, len(g) - 1)
        des = random.randint(0, len(g) - 1)

        while des == sou:
            des = random.randint(0, len(g) - 1)

        table = Udtp().topoljbf(g)
        route = Spfsearch().heapdijkstra(table, sou, des)

        while len(route) != hops + 1:  # node num (hop number = node - 1)
            des = random.randint(0, len(g) - 1)
            route = Spfsearch().heapdijkstra(table, sou, des)
        #__print_debug('source=', sou, 'des=', des)
        #__print_debug(route)
        fi_ori += Pathf()._pathf(g, route)
        tphspf = []
        yalg1 = []
        yalg2 = []

        for j in range(len(x)):
            #__print_debug("fidelity threshold: " + str(x[j]))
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
            # if enable_alg1 == 1:
            #     path1, d1, fi1, con1, th1, sumt1, times1 = Qpath().alg1(copy.deepcopy(g), sou, des, x[j], nrof_requests,
            #                                                             alg1_mode, 3)
            #     # __print_debug(path1,d1,fi1,con1,th1,sumt1)
            #
            #     time1[j] += times1
            #     tmpsf1 = 0
            #     tmpsc1 = 0
            #     tmpr1 = 0
            #     for i in range(len(fi1)):
            #         tmpsf1 += fi1[i]
            #         for c in con1[i]:
            #             tmpsc1 += c
            #         for r in d1[i]:
            #             tmpr1 += r
            #     if len(fi1) > 0:
            #         purround1[j] += tmpr1
            #         avefalg1[j] += (tmpsf1 / len(fi1))
            #         stpalg1[j] += sumt1
            #         consualg1[j] += tmpsc1
            #         countf1[j] += 1

            time_2 = time.time()
            if enable_alg2 == 1:
                path2, d2, fi2, con2, th2, sumt2, times2, num_pud, num_pud0, t_li, n, timecal = Qfind().alg2(
                    copy.deepcopy(g), sou, des, x[j], nrof_requests
                )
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

                pud_count[j] += num_pud
                pud_count0[j] += num_pud0
                # __print_debug(path2)
                __print_debug(t_li, n)
                throughput[j] += t_li
                n_ex[j] += n
                time_ori[j] += timecal[1]
                time_new[j] += timecal[0]
                if len(con2) > 0:
                    num_hop[j] += len(con2[-1])
                # fth = x[j]
                # fave=Pud().calfthave(fth,len(route)-1)
                #
                # if Pathf()._pathf(g, route) < fth:
                #     d_li = Pud().calpud(g, route, fth)
                # else:
                #     d_li=[0]*(len(route)-1)

                # sum_li = sum(d_li)
                # pud_count[i] += sum_li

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
        # __print_debug(output_result)
        # fp.write(str(x[i])+'    '+str(stphspf[i])+'    '+str(stpalg1[i])+
        # '    '+str(stpalg2[i])+'    '+str(stpalg2k[i])+'    '+str(stpalg2k3[i])+'    '+
        # str(stpalg2k4[i])+'    '+str(stpalg2k5[i])+'    '+str(avefhopcount[i])+'    '+
        # str(avefalg1[i])+'    '+str(avefalg2[i])+'    '+str(avefalg2k[i])+'    '+str(avefalg2k3[i])+
        # '    '+str(avefalg2k4[i])+'    '+str(avefalg2k5[i])+'    '+str(consuhopcount[i])+
        # '    '+str(consualg1[i])+'    '+str(consualg2[i])+'    '+str(consualg2k[i])+
        # '    '+str(consualg2k3[i])+'    '+str(consualg2k4[i])+'    '+str(consualg2k5[i])+
        # '    '+str(timeh[i])+'    '+str(time1[i])+'    '+str(time2[i])+'    '+str(time2k[i])+
        # '    '+str(time2k3[i])+'    '+str(time2k4[i])+'    '+str(time2k5[i])+'\n')
        if save_output:
            fp.write(output_result)
    if save_output:
        fp.close()

    save_dir = "./output/graph_fidelity/comparison-data"
    # if show_plot:
    #     # Save data to CSV file
    #     now = datetime.now()
    #     date_str = now.strftime('%Y%m%d')  # YearMonthDay
    #     time_str = now.strftime('%H%M%S')  # HourMinuteSecond
    #     date_dir = os.path.join(save_dir, date_str)
    #     os.makedirs(date_dir, exist_ok=True)
    #     csv_filename = os.path.join(date_dir, f"performance_comparison_without_QEC_{time_str}.csv")
    #     with open(csv_filename, mode='w', newline='') as csvfile:
    #         writer = csv.writer(csvfile)
    #         # Write header
    #         header = ["fth", "Q-FIND_throughput", "Q-PATH_throughput", "HSPF_throughput", "Q-LEAP_throughput"]
    #         writer.writerow(header)
    #         # Write data rows
    #         for i in range(len(x)):
    #             row = [
    #                 round(x[i], 2),
    #                 n_ex[i],
    #                 stpalg1[i] if enable_alg1 else "",
    #                 stphspf[i] if enable_Hspf else "",
    #                 stpalg2[i]
    #             ]
    #             writer.writerow(row)
    #     print(f"CSV data saved to: {csv_filename}")

    #     plt.figure()
    #     plt.plot(x, np.multiply(n_ex, [1 / count]), color='red', label='Q-FIND')
    #     if enable_alg1:
    #         plt.plot(x, stpalg1, color='green', label='Q-PATH')
    #     if enable_Hspf:
    #         plt.plot(x, stphspf, color='blue', label='HSPF')
    #     plt.plot(x, stpalg2, color='black', label='Q-LEAP')
    #     plt.title("Q-FIND performance comparison")
    #     plt.xlabel('fth')
    #     plt.ylabel('expect throughput')
    #     plt.legend()
    #     # Save plot to specified path, create directory if not exists
    #     save_dir = ".\output\graph_fidelity\comparison-plot"
    #     os.makedirs(save_dir, exist_ok=True)
    #     save_path = os.path.join(save_dir, "performance_comparison_with_QEC.png")
    #     plt.savefig(save_path)
    #     print(f"Plot saved to: {save_path}")
    #     plt.show()
        # plt.figure()
        # plt.plot(x, np.multiply(n_ex, [1 / count]), color='red', label='Q-FIND')
        # if enable_alg1:
        #     plt.plot(x, stpalg1, color='green', label='Q-PATH')
        # if enable_Hspf:
        #     plt.plot(x, stphspf, color='blue', label='HSPF')
        # plt.plot(x, stpalg2, color='black', label='Q-LEAP')
        # plt.title("Q-FIND performance comparison")
        # plt.xlabel('fth')
        # plt.ylabel('expect throughput')
        # plt.legend()
        #     # Save plot to specified path, create directory if not exists
        # save_dir = ".\output\graph_fidelity\comparison-plot"
        # os.makedirs(save_dir, exist_ok=True)
        # save_path = os.path.join(save_dir, "performance_comparison_with_QEC.png")
        # plt.savefig(save_path)
        # print(f"Plot saved to: {save_path}")
        # plt.show()

    # sou1 = 9
    # des1 = 32
    #
    # ng=Udtp().topoljbf(g)
    # li=Spfsearch().heapdijkstra(ng,sou1, des1)
    #
    # __print_debug(sou1, des1, li)
    # fth = 0.75
    # fave=Pud().calfthave(fth,len(li)-1)
    #
    # if Pathf()._pathf(g, li) < fth:
    #     d_li = Pud().calpud(g, li, fave)
    #
    # __print_debug(fave, d_li, sum(d_li))
    # __print_debug(len(li))
    # __print_debug(len(g))
    # __print_debug(pud_count)
    # __print_debug(x)
    n_ex = np.multiply(n_ex, [1 / count])
    pud_count = np.multiply(pud_count, [1 / count])
    pud_count0 = np.multiply(pud_count0, [1 / count])
    time_ori = np.multiply(time_ori, [1000 / count])
    time_new = np.multiply(time_new, [1000 / count])
    num_hop = np.multiply(num_hop, [1 / count])
    fi_ori = fi_ori / count

    __print_debug("----------------------------------------------------------------------")
    __print_debug("Average num of purification (Q-FIND):", pud_count0)
    __print_debug("Average num of purification (Q-LEAP)", pud_count)
    __print_debug("Average num of hop (Q-LEAP):", num_hop)
    __print_debug("Average throughput (Q-FIND):", n_ex)
    __print_debug("Average throughput (Q-LEAP):", stpalg2)
    __print_debug("Average fidelity (Q-FIND):", fi_ori)
    __print_debug("Average fidelity (Q-LEAP):", avefalg2)
    __print_debug("Average time (Q-FIND):", time_ori)
    __print_debug("Average time (Q-LEAP)", time_new)
    __print_debug("Average distance for", hops, "hops:", calc_average_distance(hops))

    if save_output:
        now = datetime.now()
        filename2 = f'Output_data_{now.strftime("%m%d_%H%M")}.txt'
        fp = open(os.path.join(output_dir, filename2), 'w')
        __print_debug("file saving in:", filename2)
        fp.write(str(pud_count0) + '\n')  # 1, Average num of purification (Q-FIND)
        fp.write(str(pud_count) + '\n')  # 2. Average num of purification (Q-LEAP)
        fp.write(str(num_hop) + '\n')  # 3. Average num of hop (Q-LEAP)
        fp.write(str(n_ex) + '\n')  # 4. Average throughput (Q-FIND)
        fp.write(str(stpalg2) + '\n')  # 5. Average throughput (Q-LEAP)
        fp.write(str(fi_ori) + '\n')  # 6. Average fidelity (Q-FIND)
        fp.write(str(avefalg2) + '\n')  # 7. Average fidelity (Q-LEAP)
        fp.write(str(time_ori) + '\n')  # 8. Average time (Q-FIND)
        fp.write(str(time_new) + '\n')  # 9. Average time (Q-LEAP)
        fp.close()

        return filename2
