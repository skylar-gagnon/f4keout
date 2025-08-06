# Granularity
This experiment is designed to recreate the primary experiment for the MemJam paper, as well as test F4kEOUT in the same conditions. It does this by using a similar structure to the contention experiment, however it tests the following addresses conditions: (1) same, (2) non-aliasing, (3) full-aliasing, and (4) several partial-aliasing addresses. The same address is identical to the victim address for all bits, not just the lower 12. The non-aliasing address has 0 overlapping bits. The full-aliasing address has all [11:0] bit overlapping. The partial-aliasing addresses have a subset of the [11:0] bit ovelapping, this includes the cache-line bits [11:6], the offset bits [5:0], and the middle bits [8:3]. It also differs from the contention experiment as it uses the AL registers, as they did in MemJam, instead of the RAX registers. It will test all address types over all possible read/write scenarios.

## How to Run
After updating the contention.c program with the proper cores, run the experiment by executing the following command. This will generate a JSON file named after the start time of the experiment in the created data/csvs directory, unless specified otherwise. The attack type must be either 'f4keout' or 'memjam' and determines which attack is run. The -i and -o flag are both optional:
```
python3 run.py ATTACK_TYPE -i/--its [NUM EXPERIMENTS] -o/--out [OUTPUT JSON]
```
To graph the data execute the following command. The plot will be saved to the data/plots folder unless specified otherwise using the -o flag. Additionally, if you do an experiment with -i 1 during the run stage, you can plot histograms instead of the typical graphs using the -s flag:
```
python3 graph.py path/to/json -o/--out [OUTPUT PNG] -s
```

## Graph Interpretation
Each experiment will generate one graph consisting of 4 sub-plots which represent 4 instruction scenarios. Each plot will showcase the results of ITS number of experiments, which by default is 25, with the y-axis showing average cycle count and x-axis showing experiment number. Each experiment produces 6 points: (1) a green point representing the same address, (2) a blue point representing a non-aliasing address, (3) an orange point representing a full-aliasing address, (4) a red point representing a cache-line partial overlap, (5) a magenta point representing an offset partial overlap, and (6) a purple point representing a middle partial overlap.

## Findings
The following is an example of graphs generated on an 11th Gen Intel(R) Core(TM) i9-11900K.
#### MemJam
![example](../../images/granularity-memjam-example.png "Example of a MemJam Graph")
#### F4kEOUT
![example](../../images/granularity-f4keout-example.png "Example of a F4kEOUT Graph")

From the MemJam graph it is clear the results from the original paper no longer hold true on newer gen CPUs, as a full-aliasing address is not differentiable from a partial-aliasing address on the 11th gen Intel processor. Additionally we can see F4kEOUT shows interesting results in the VR-AR and VW-AW. It is possible to differentiate the cache-line and full- aliasing for both scenarios whereas MemJam cannot.