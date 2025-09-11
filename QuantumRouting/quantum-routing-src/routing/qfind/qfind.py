import time

from routing.path.pathf import Pathf
from routing.pud import Pud
from routing.spfsearch import Spfsearch
from routing.throughput import Etp
from routing.topology.updatetopo import Udtp


class Qfind:
    def __init__(self):
        self.path = []  # save found path
        self.fi = []  # stores the desired fidelity of this path
        self.d = []  # store the number of entanglements
        self.con = []  # store entanglement consumption number
        self.th = []  # expected throughput of each path
        self.sumt = 0  # total throughput

    def alg2(self, network, source, des, fth, request):
        self.source = source
        self.des = des
        self.fth = fth
        self.request = request
        times = 0
        itera = 0
        timecal = [0, 0]
        time_start = time.time()
        """#network=Net().network  #存入拓扑
        network=Vtopo().creatbasicvtopo(network)  #预处理拓扑，转换为合适的格式
        Pud().calftable(network[1]) #计算ftable
        newedge=Udtp().udtp(network[1],fth)  #删边
        g=Vtopo().creatvtopo([network[0],newedge])  载入最终拓扑"""
        g = network
        # calculate ftable
        Pud().calftable(g)
        ng_fidelity = Udtp().topoljbf(g)
        # print(f'Check the table Q-LEAP with {fth} in fidelity has {len(ng_fidelity)} values: {ng_fidelity}\n')
        # delete borders
        Udtp().udtp(g, self.fth)
        ng_fidelity = Udtp().topoljbf(g)
        # print(f'Check the table Q-LEAP with {fth} in fidelity has {len(ng_fidelity)} values AFTER: {ng_fidelity}\n')
        #SPF Searching
        num_pud = 0
        num_pud0 = 0
        t_li = 0
        n = 0
        time_latency = 0
        while True:
            # topology converted to adjacency list
            ng = Udtp().topoljbf(g)
            time_0 = time.time()
            li = Spfsearch().heapdijkstra(ng, self.source, self.des)
            times += time.time() - time_0
            if len(li) <= 1:  # determine whether to find a way
                break
            # self.path.append(li)
            # calculate fave
            fave = Pud().calfthave(self.fth, len(li) - 1)
            # purification decision
            if Pathf()._pathf(g, li) < self.fth:
                d_li = Pud().calpud(g, li, fave)
                # self.d.append(d_li)  # purification decision
            else:
                d_li = [0] * (len(li) - 1)
                # self.d.append(d_li)  # 不需要提纯
            # print(Pathf()._pathf(g, li), d_li, fave)
            # Determine whether there are sufficient resources on the path
            # n=1
            if itera == 0:
                num_pud0 = sum(d_li)

            num_pud = sum(d_li)

            if Udtp().preudtppath(g, li, d_li):
                self.d.append(d_li)
                self.path.append(li)
                # 计算在该路径上消耗单份提纯资源的期望吞吐量
                t_li = Etp().caletp(g, li, d_li)
                # 计算路径理论保真度
                self.fi.append(Pathf()._epathf(g, li, d_li))
                # 计算该路径上所有资源的期望吞吐量
                n = Etp().calpathsumth(g, li, d_li)
                patht_li = n * t_li
                # time_latency += calculate_total_time_for_route(li, dictnode)
                timecal[0] += (time.time() - time_start)
                if self.sumt + patht_li >= self.request:  # The path resource is sufficient to satisfy the request
                    for i in range(1, n + 1):
                        if self.sumt + i * t_li >= self.request:
                            self.th.append(i * t_li)
                            self.sumt = self.sumt + i * t_li
                            self.con.append(Etp().calactcon(d_li, i))
                            #time_latency += calculate_total_time_for_route(li, dictnode)
                            break
                    break

                else:  # 该路径总资源不满足需求，删去该路径重新查找
                    self.th.append(patht_li)
                    self.sumt = self.sumt + patht_li
                    self.con.append(Etp().calactcon(d_li, n))
                Udtp().udtppath(g, li, Etp().calactcon(d_li, n), self.fth)
                itera += 1
            """else:
                t_li=0
                self.fi.append(0)"""
            # 更新路径容量
            # Udtp().udtppath(g,li,Etp().calactcon(d_li,n),self.fth)
        timecal[1] += (time.time() - time_start)
        
        # print("Calculate total latency in Q-LEAP case:")
        # print(f"Final check in Q-LEAP case: has {li} route and {time_latency}ms")
        # actualpath,pathfi,pathd,pathth,countnz=Patharr().patharr(self.path,self.fi,self.d,self.th)
        return self.path, self.d, self.fi, self.con, self.th, self.sumt, times, num_pud, num_pud0, t_li, n, timecal
        # print('path=',self.path)
        # print('through=',self.sumt)
        # print('expect fi=',self.fi)
        # print('pur decision=',self.d)