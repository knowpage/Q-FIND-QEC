# routing/qfind

This package contains the Q-FIND routing algorithm.
It outputs 2 files (both in `output_dir` specified in `config.ini`)
- `Output_data_xxxxxx.txt`: data used for plotting in the
_Quantum Error Corrected Fidelity Routing Resign for Long-distance Quantum Networks_
- `Single_SDPair_vs_Fidelity.txt`: data used for plotting in the original referenced paper
_Fidelity-Guaranteed Entanglement Routing in Quantum Networks_'s style

Each run of Q-FIND takes much time as Q-LEAP, about <1 second per run.
<br>For example, `count=100` should take no more than 100 seconds

Be careful when `enable_qpath=1` since that routing algorithm takes much longer to run

Running with random topology and/or random fidelity was not tested for issues or errors.
