# Address Effect: Full Sweep Experiment
This experiment will sweep the entire 4k range (i.e. addresses 0x...000 - 0x...FFF) to see if certain addresses incite more or less contention. This will record data from two attacker addresses, one held constant throughout the sweep and one that is always aliasing with the victim address.

## How to Run
After updating the contention.c program with the proper cores, run the experiment by executing the following command. This will generate a CSV file named after the start time of the experiment in the created data/csvs directory:
```
python3 run.py
```
To graph the data execute the following command. If the const flag is used, the constant address data will be plotted, otherwise the aliasing data will be plotted:
```
python3 graph.py path/to/csv [OPTIONAL: -c/--const]
```

## Graph Interpretation
Each experiment will generate 8 graphs, 2 for each read/write scenario. These can be found in the generated data/plots directory and are labeled Vx-Ay_fulladdr and Vx-Ay_partaddr, where x and y represent the victim and attacker operation respectively. The fulladdr graphs shows a heat map of the observed latency at every address, whereas the partaddr graph averages all addresses with matching bits [11:8] and therefore only shows addresses 0x...00 - 0x...FF.

## Findings
The following is an example of a graph generated on an 11th Gen Intel(R) Core(TM) i9-11900K using the Vw-Ar aliasing data.
![example](../../../images/address_effect-full_sweep-example.png "Example of a Vw-Ar_fulladdr Graph")

There are clear vertical stripes at the end of every cache-line, this is a result of the memory being accessed being split between two cache-lines which is further explored in the reg_type experiment. These lines also occur when the attacker address is held constant, meaning it is not solely a self inflicted slowdown. Otherwise, there is minimal deviation in latency. There is one other interesting feature which is the 0xE00 ~ 0xE50 range. This range consistently generates a very high/very low contention pocket in all scenarios. The reason for this is unknown. Although not shown on this particular graph, it is possible to see inconsistent 'squiggles' in a repeating pattern. This was found to be a result of the frequency shifting throughout the runtime of the experiment. To validate, consider fixing the frequency of the proccesor or changing frequency governors.