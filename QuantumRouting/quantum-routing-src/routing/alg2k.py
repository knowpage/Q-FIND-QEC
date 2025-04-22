import time

from routing.pud import *
from routing.spfsearch import *
from routing.topology.updatetopo import *


class Alg2k:
    def __init__(self):
        self.path = []  # save found path
        self.fi = []  # stores the desired fidelity of this path
        self.d = []  # store the number of entanglements
        self.con = []  # store entanglement consumption number
        self.th = []  # expected throughput of each path
        self.sumt = 0  # total throughput

    def alg2k(self, network, source, des, fth, request, k=2):
        self.source = source
        self.des = des
        self.fth = fth
        self.request = request
        self.k = k
        times = 0
        """#network=Net().network  #存入拓扑
        network=Vtopo().creatbasicvtopo(network)  #预处理拓扑，转换为合适的格式
        Pud().calftable(network[1]) #计算ftable
        newedge=Udtp().udtp(network[1],fth)  #删边
        g=Vtopo().creatvtopo([network[0],newedge])  载入最终拓扑"""
        g = network
        # calculate ftable
        Pud().calftable(g)
        # delete borders
        Udtp().udtp(g, self.fth)
        # SPF Searching
        while True:
            # topology converted to adjacency list
            ng = Udtp().topoljbf(g)
            time_0 = time.time()
            liset = Spfsearch().kmaxf(ng, self.source, self.des, self.k)
            times += time.time() - time_0
            if len(liset) == 0:  # determine whether there is an optional path
                break

            # find the path with minimum cost
            mincost = sys.maxsize
            for i in liset:
                tmpfave = Pud().calfthave(self.fth, len(i) - 1)  # calculate fave
                if Pathf()._pathf(g, i) < self.fth:
                    td_li = Pud().calpud(g, i, tmpfave)
                # self.d.append(d_li)  # purification decision
                else:
                    td_li = [0] * (len(i) - 1)  # no need for purification
                if Pathf().ccost(td_li) < mincost:
                    mincost = Pathf().ccost(td_li)
                    d_li = td_li
                    li = i

            # Determine whether there are sufficient resources on the path
            n = 1
            if Udtp().preudtppath(g, li, d_li):
                self.d.append(d_li)
                self.path.append(li)
                # Calculate the expected throughput consuming unit purification times on this path
                t_li = Etp().caletp(g, li, d_li)
                # compute path theory fidelity
                self.fi.append(Pathf()._epathf(g, li, d_li))
                # Calculate the expected throughput of all resources on this path
                n = Etp().calpathsumth(g, li, d_li)
                patht_li = n * t_li
                if self.sumt + patht_li >= self.request:  # The path resource is sufficient to satisfy the request
                    for i in range(1, n + 1):
                        if self.sumt + i * t_li >= self.request:
                            self.th.append(i * t_li)
                            self.sumt = self.sumt + i * t_li
                            self.con.append(Etp().calactcon(d_li, i))
                            break
                    break

                else:  # The total resources of this path do not meet the demand. Delete this path and search again.
                    self.th.append(patht_li)
                    self.sumt = self.sumt + patht_li
                    self.con.append(Etp().calactcon(d_li, n))

            """else:
                t_li=0
                self.fi.append(0)"""
            # update path capacity
            Udtp().udtppath(g, li, Etp().calactcon(d_li, n), self.fth)

        # actualpath,pathfi,pathd,pathth,countnz=Patharr().patharr(self.path,self.fi,self.d,self.th)
        return self.path, self.d, self.fi, self.con, self.th, self.sumt, times
        # print('path=', self.path)
        # print('through=',self.sumt)
        # print('expect fi=', self.fi)
        # print('pur decision=',self.d)
