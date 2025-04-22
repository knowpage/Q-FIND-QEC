import os

import numpy as np
import output


def gen_noiseless_qec():
    noiseless = np.genfromtxt(os.path.join(output.PATH, 'graph_fidelity', 'trans_noiseless.txt'))
    noisy = np.genfromtxt(os.path.join(output.PATH, 'graph_fidelity', 'trans_noisy.txt'))
    noisy_qec = np.genfromtxt(os.path.join(output.PATH, 'graph_fidelity', 'trans_noisy_QEC.txt'))

    res = np.clip(noiseless - noisy + noisy_qec, 0.0, 1.0)

    with open(os.path.join(output.PATH, 'graph_fidelity', 'trans_noiseless_QEC.txt'), 'w') as f:
        for val in res:
            f.write(str(val) + '\n')

    return np.clip(noiseless - noisy + noisy_qec, 0.0, 1.0)
