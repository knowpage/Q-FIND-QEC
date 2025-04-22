# qec

This module adds noise and performs the Quantum Error Correction (QEC) on the input noiseless graph fidelity data.

The main file is `error_correction.py`. It reads input from `/input/graph_fidelity/`.

Amplitude damping noise is added using a unitary gate with a random parameter sampled from the normal distribution.

The QEC is intended to be an implementation of the five-qubit error correction code.

Files other than the main file are used for testing.