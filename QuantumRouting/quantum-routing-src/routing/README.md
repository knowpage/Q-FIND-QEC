# routing

this package contains everything used for routing algorithms and the algorithms themselves

- HSPF (hopspf): hops shortest path first - proposed by C. Li, et al.
- Q-PATH proposed in _Fidelity-Guaranteed Entanglement Routing in Quantum Networks_. It searches for the best possible path, taking a long time to run.
- Q-LEAP also proposed in _Fidelity-Guaranteed Entanglement Routing in Quantum Networks_. It achieves near optimal path with a much faster running time.

each algorithm takes a different time to run in each simulation and parameters

QEC should take less than 10 seconds to run (including debug logging)

HSPF and Q-LEAP should take no more than 10 ms to run each time

Q-PATH, however, has a very high variance in running time, taking anywhere from a few milliseconds to several minutes.

All algorithms take significantly more time in multiple SD pairs simulations, up to 100 times slower compared to single SD pair simulations.

With all algorithms enabled, this table shows an estimation of running time of each simulation

| simulation | x_start, x_end, x_step | time per loop count (minutes) | time for `count=10` (minutes) |
|:----------:|------------------------|:-----------------------------:|:-----------------------------:|
|     t1     | `(0.55, 0.95, 0.05)`   |              2.5              |              25               |
|     t2     | `(10, 100, 10)`        |               2               |              20               |
|     t3     | `(0.55, 0.95, 0.05)`   |              20               |              200              |
|     t4     | `(10, 100, 10)`        |              30               |              300              |
|     t5     | `(1, 7, 1)`            |              20               |              200              |
|     t6     | `(0.7, 0.95, 0.05)`    |               5               |              50               |

Keep in mind that the running times are also affected by your system.
In this example they are run on an Intel Core i7-8750h at 2.9 GHz clock speed max.

The routing algorithms does not seem to utilize any parallelization.

[`latency_cal.py`](latency_cal.py) is runnable. It calculates the latency of Q-FIND and Q-LEAP
