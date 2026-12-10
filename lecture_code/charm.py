import charm4py
import numpy as np
from charm4py import charm, Chare, Group, Reducer, Future
import time

class Simple(Chare):
    def sayHi(self):
        print('Hello from PE', charm.myPe())
        return 'hi done'

def main(arg):
    print("start is on PE", charm.myPe())
    chare = Chare(Simple, onPE=1)
    chare.sayHi()
    charm.exit()


# charm.start(main)

class Exp(Chare):
    def exp(self, x) :
        print("on PE", charm.myPe())
        np.exp(x)

def main2(arg):
    N = 100000000
    x = np.random.random(N)
    exp_grp = Group(Exp)
    start = time.time()
    exp_grp[0].exp(x[:N//2])
    exp_grp[1].exp(x[N//2:])
    charm.waitQD()
    print("Wall clock: ", time.time() - start)
    charm.exit()

# charm.start(main2)
#############

class Exp2(Chare):
    def exp(self, x, cb) :
        print("on PE", charm.myPe())
        np.exp(x)
        self.contribute(None, Reducer.nop, cb)

def main3(arg):
    N = 100000000
    x = np.random.random(N)
    exp_grp = Group(Exp2)
    f = Future()
    start = time.time()
    exp_grp[0].exp(x[:N//2], f)
    exp_grp[1].exp(x[N//2:], f)
#   Are these data races?
    x[0] = 1e6
    x[-1] = 1e6
    print("Wall clock: ", time.time() - start)
    f.get()
    print("Really done: ", time.time() - start)
    charm.exit()

charm.start(main3)
