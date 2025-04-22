"""
This file is originally used for simulating routing algorithms.
The main.py file at the root directory should work the same way but hopefully easier configurations and cleaner code
"""

from routing.t1 import *
from routing.t2 import *
from routing.t3 import *
from routing.t4 import *
from routing.t5 import *
from routing.t6 import *

NO_OF_EDGES = 122  # number of edges - |E|

# simulation1 : fth as independent variable, single sd
# simulation2 : c as independent variable, single sd
# simulation3 : fth as independent variable, multiple sd
# simulation4 : c as independent variable, multiple sd
# simulation5 : sd number as independent variable
# simulation6 : shared bottleneck sd selection

# Simulation running selection, 0: not running.
sim1 = 0
sim2 = 0
sim3 = 1
sim4 = 1
sim5 = 0
sim6 = 0
# parameter settings
if sim1 == 1:
    s1_count = 10  # number of runs
    s1_x = np.arange(0.55, 0.95, 0.05)  # fth interval
    s1_topology_fidelity_mode = 1  # Mode 0 = regeneration, mode 1 = reading the previously saved link fidelity value.
    s1_nrof_requests = 50  # Number of requested connections for a single S-D pair
    s1_alg1_mode = 1  # Alg1 operating mode, 0: BFS search, 1: k-shortest
    s1_link_capacity = 50  # link capacity settings
    s1_random_topology = 0  # Random topology settings, 1 = open
    s1_random_topology_mode = 0  # 0: generated randomly every time, 1: reads the topology in the file.
    s1_random_topology_nodes_num = 5  # number of random topology nodes

if sim2 == 1:
    s2_count = 1000  # 运行次数
    s2_x = np.arange(10, 100, 10)  # 链路容量区间
    s2_topology_fidelity_mode = 1  # 模式0代表重新生成，模式1代表读取之前保存的链路保真度数值
    s2_nrof_requests = 100  # 单S-D pair的请求connection数量
    s2_alg1_mode = 1  # Alg1的运行模式，BFS搜索为0，k-shortest为1
    s2_req_fth = 0.7  # 请求fth设置
    s2_random_topology = 0  # 随机拓扑设置，1代表开启
    s2_random_topology_mode = 0  # 0代表每次生成随机的，1代表读取文件中的拓扑
    s2_random_topology_nodes_num = 5  # 随机拓扑节点数量
if sim3 == 1:
    s3_count = 10  # 运行次数
    s3_x = np.arange(0.55, 0.95, 0.05)  # fth区间
    s3_sumreq = 200  # 总需求
    s3_link_capacity = 50  # 链路容量设置
    s3_norfSD_Pair = 4  # SD对数量
    s3_pathselection = 0  # The order of path allocation resources, 0 means according to the degree of freedom,
    # 1 means randomly。
    s3_topology_fidelity_mode = 1  # 模式0代表重新生成，模式1代表读取之前保存的链路保真度数值
    s3_read_random_SDpair = 0  # Whether to read the SD pair to ensure the consistency of the simulation, 0: read
    s3_random_topology = 0  # random topology settings 1 means random, 0: backbone
    s3_random_topology_mode = 0  # 0 means it is generated randomly every time,
    # 1 means it reads the topology in the file.
    s3_random_topology_nodes_num = 5  # number of random topology nodes
    s3_alpha_star = 0.5
    s3_beta_star = 0.5
    s3_alpha = s3_alpha_star / (NO_OF_EDGES * 2)
    s3_beta = s3_beta_star / (NO_OF_EDGES * s3_link_capacity)  # -10/(122*s3_link_capacity)
if sim4 == 1:
    s4_count = 10  # 运行次数
    s4_x = np.arange(10, 91, 10)  # 链路容量区间
    s4_sumreq = 200  # 总需求
    s4_req_fth = 0.7  # 请求fth设置
    s4_norfSD_Pair = 4  # SD对数量
    s4_pathselection = 1  # 路径分配资源顺序，0表示按照自由度，1表示随机。
    s4_topology_fidelity_mode = 1  # 模式0代表重新生成，模式1代表读取之前保存的链路保真度数值
    s4_read_random_SDpair = 0  # 是否通过读取SDpair对，以保证仿真的一致性
    s4_random_topology = 0  # 随机拓扑设置，1代表开启
    s4_random_topology_mode = 0  # 0代表每次生成随机的，1代表读取文件中的拓扑
    s4_random_topology_nodes_num = 5  # 随机拓扑节点数量
    s4_alpha = 0.5
    s4_beta = 0.5
if sim5 == 1:
    s5_count = 10  # number of runs
    s5_x = np.arange(1, 7)  # sd quantity interval
    s5_topology_fidelity_mode = 1  # Mode 0 represents regeneration,
    # mode 1 represents reading the previously saved link fidelity value.
    s5_fth = 0.7  # end to end fidelity threshold
    s5_sumreq = 100  # total number of requested connections
    s5_link_capacity = 50  # link capacity settings
    s5_save_mode = 1  # save this randomly generated s-d pair
    s5_read_mode = 0  # read the previously randomly generated s d pair
    s5_alpha = 0.5
    s5_beta = 0.5
if sim6 == 1:
    s6_count = 1  # 运行次数
    s6_x = np.arange(0.7, 0.9, 0.05)  # fth区间
    s6_sumreq = 4  # 总需求
    s6_link_capacity = 10  # 链路容量设置
    s6_norfSD_Pair = 4  # SD对数量
    s6_pathselection = 0  # 路径分配资源顺序，0表示按照自由度，1表示随机。
    SDselection = 1  # 选择选项，1代表同源sd,0表示不同源sd
    s6_topology_fidelity_mode = 1  # 模式0代表重新生成，模式1代表读取之前保存的链路保真度数值
    s6_read_random_SDpair = 0  # 是否通过读取SDpair对，以保证仿真的一致性
    s6_random_topology = 0  # 随机拓扑设置，1代表开启
    s6_random_topology_mode = 0  # 0代表每次生成随机的，1代表读取文件中的拓扑
    s6_random_topology_nodes_num = 5  # 随机拓扑节点数量
    s6_alpha = 1 / (NO_OF_EDGES * 2)
    s6_beta = 10 / (NO_OF_EDGES * s6_link_capacity)

# simulation run
if sim1 == 1:
    SingleSdFth(s1_count, s1_x, s1_topology_fidelity_mode, s1_nrof_requests, s1_alg1_mode, s1_link_capacity,
                s1_random_topology, s1_random_topology_mode, s1_random_topology_nodes_num)
if sim2 == 1:
    SingleSdC(s2_count, s2_x, s2_topology_fidelity_mode, s2_nrof_requests, s2_alg1_mode, s2_req_fth, s2_random_topology,
              s2_random_topology_mode, s2_random_topology_nodes_num)
if sim3 == 1:
    MultiSdFth(s3_count, s3_x, s3_sumreq, s3_link_capacity, s3_norfSD_Pair, s3_topology_fidelity_mode,
               s3_read_random_SDpair, s3_random_topology, s3_random_topology_mode, s3_random_topology_nodes_num,
               s3_alpha, s3_beta, s3_pathselection)
if sim4 == 1:
    MultiSdC(s4_count, s4_x, s4_sumreq, s4_req_fth, s4_norfSD_Pair, s4_topology_fidelity_mode, s4_read_random_SDpair,
             s4_random_topology, s4_random_topology_mode, s4_random_topology_nodes_num, s4_alpha, s4_beta,
             s4_pathselection)
if sim5 == 1:
    Sd(s5_count, s5_x, s5_topology_fidelity_mode, s5_fth, s5_sumreq, s5_link_capacity, s5_save_mode, s5_read_mode,
       s5_alpha, s5_beta)
if sim6 == 1:
    MultiSdSecFth(s6_count, s6_x, s6_sumreq, s6_link_capacity, s6_norfSD_Pair, SDselection, s6_topology_fidelity_mode,
                  s6_read_random_SDpair, s6_random_topology, s6_random_topology_mode, s6_random_topology_nodes_num,
                  s6_alpha, s6_beta, s6_pathselection)
