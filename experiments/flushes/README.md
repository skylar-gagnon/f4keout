# Flushes
This experiment is designed to explore the odd behavior exhibited by the Attacker flush scenarios. It does this by continuously running Victim read/write instructions at a fixed address while the Attacker thread averages 50,000 measurements at every offset in the 4k range (i.e. 0x000 - 0xFFF). The Victim address is held at a constant of 0xC38 (A cache set of 48 and an offset of 56).

## How to Run
After updating the contention.c program with the proper cores, run the experiment by executing the following command. This will generate a CSV file named after the start time of the experiment in the created data/csvs directory, unless specified otherwise. The -o flag are both optional:
```
python3 run.py -o/--out [OUTPUT CSV]
```
To graph the data execute the following command. The plot will be saved to the data/plots folder unless specified otherwise using the -o flag:
```
python3 graph.py path/to/csv -o/--out [OUTPUT PNG]
```

## Graph Interpretation
Each experiment will generate 4 graphs, 2 graph for each scenario (Victim read/write). These can be found in the generated data/plots directory. The two graphs display the same data in different formats, there is a heat map of which the y-axis represents the cache set, the x-axis represents the offset, and the color represents the cycle count measured. The other graph shows the same data compressed by one dimension, and shows the cycle count on the y-axis and the least significant 12 bits of the address on the x-axis.

## Findings
The following is an example of a graph generated on an 11th Gen Intel(R) Core(TM) i9-11900K.
![example](../../images/flushes-example.png "Example of a Flushes Experiment Graph")

As evident by the graphs there is no connection between the Victim's operations and the cycle count of the Attacker's operations. These graphs are also inconsistent and will vary every experiment. They sometimes do appear similar, especially the heat maps, but it is entirely unknown and unexplored what is causing the high latenecy areas.