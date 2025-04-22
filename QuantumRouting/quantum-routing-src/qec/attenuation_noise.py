import os

import numpy as np
import config
import output

import routing.path.Distcal as Distcal
from routing.topology.network import Net


def attenuation_noise(distance: float | np.ndarray | list[float]):
    return 1 - config.Noise.attenuation_mu * (1 + np.exp(-np.sqrt(distance) / config.Noise.attenuation_L))


def add_atten_noise(base_fidelity: np.ndarray | list[float],
                    distance: np.ndarray | list[float]):
    return base_fidelity - attenuation_noise(distance)


def gen_atten_fidelity(base_fidelity_file: str,
                       output_file: str = os.path.join(output.PATH, 'graph_fidelity', 'trans_noisy_atten.txt')):
    data = np.genfromtxt(base_fidelity_file, dtype=float, delimiter='\n')
    edges = Net().network[1]
    distances = {tuple(sorted(edge[:2])): edge[2] for edge in Distcal.edges}
    distance = [distances[tuple(sorted(edge))] for edge in edges]

    atten_fidelity = add_atten_noise(data, distance)

    with open(output_file, 'w') as f:
        for fid in atten_fidelity:
            f.write(f'{fid}\n')

    return output_file
