from routing.throughput import *


class Link:  # define edge structure
    def __init__(self, fr=None, to=None, c=0, f=0, p=0, isconnected=False):
        self.fr = fr
        self.to = to
        self._p = p  # entanglement exchange success rate
        self._c = c  # Link capacity: temporarily refers to the number of entanglements
        self._f = f  # entangled fidelity
        self._isconnected = isconnected
        self.ftable = []

    def dellink(self):  # delete this edge
        self._p = 0
        self._c = 0
        self._f = 0
        self._isconnected = False
        self.ftable = []

    def calftable1(self):  # Taking 2**n as the purification cost
        self.ftable = []
        tmpc = self._c
        tmpf = self._f
        if tmpc == 0:
            return
        self.ftable.append([tmpf, tmpc, 1])
        i = 1
        while tmpc > 1:
            tmpc = tmpc // 2
            tmpf = Etp().calfg(tmpf)
            i = i + 1
            self.ftable.append([tmpf, tmpc, i])

    def calftable(self):  # taking n as the purification cost
        self.ftable = []
        tmpc = self._c
        tmpf = self._f
        if tmpc == 0:
            return
        i = 1
        self.ftable.append([tmpf, tmpc, 1])
        while tmpc > 1:
            tmpc = tmpc - 1
            tmpf = Etp().calfgn(tmpf, self._f)
            i = i + 1
            self.ftable.append([tmpf, tmpc, i])
