# output

This directory contains any output from the program.

Any other added outputs should be in a subdirectory in here.

You can get the path of this folder in a Python script by importing this module `import output`
and accessing `output.PATH`

Example:
```python
import output

output_file = output.PATH + "/graph_fidelity/graph_fidelity_data_test.txt"
with open(output_file, 'w+') as f:
    print(f.write("test"))
```