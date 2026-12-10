from mpi4py import MPI
import numpy as np
# This is as large as I can go without running out of memory
N = 100000000

comm = MPI.COMM_WORLD
rank = comm.Get_rank()

# passing Data
if rank == 0:
    x = np.random.random(N)
    comm.Send(x[N//2:], dest=1, tag=77)
elif rank == 1:
    x = numpy.empty(N//2)
    comm.Recv(x, source=0, tag=77)

np.exp(x)

comm.Reduce(x[0], sum, MPI.SUM)
# Other collectives:
# comm.Broadcast(): one process sends its data to every other process
# comm.Barrier(): wait for all processes to reach this point.

