# output/graph_fidelity

This subdirectory contains the noiseless graph fidelity data from the module `quantum_properties.graph_fidelity_gen`, and noisy and noisy+QEC graph fidelity data from the module `qec`

- `trans` refers to transmission noise. `trans_noiseless` means noiseless transmission, but system noise is present.
- Noiseless systems just means fidelity is 1 in all links, although this is not used yet.
- `atten` refers to attenuation noise.
- `QEC` refers to performing QEC after the noise.

The following is the source of each file
- `trans_noiseless.txt`: unknown source code to generate. presumably from some `qiskit` code
- `trans_noisy.txt`, `trans_noisy_qec.txt`: from `qec/error_correction.py`
- `trans_noiseless_qec.txt`: from `trans_noiseless.txt` - `trans_noisy.txt` + `trans_noisy_qec.txt` (clipped to [0.0, 1.0])
- `trans_noiseless_atten.txt`, `trans_noisy_atten.txt`, `trans_noisy_qec_atten.txt`: from adding attenuation error according to proposed equation for fidelity to their corresponding files. See more in `qec/attenuation_noise.py`
