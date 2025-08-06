# Data Effect
This experiment measures the cycles taken to execute two aliasing instructions, one with matching data and one with opposite data (i.e. bitwise !(matching data)).

## How to Run
After updating the contention.c program with the proper cores, run the experiment by executing the following command. This will generate a CSV file named after the start time of the experiment in the created data/csvs directory, unless specified otherwise. The -i and -o flag are both optional:
```
python3 run.py -i/--its [NUM EXPERIMENTS] -o/--out [OUTPUT CSV]
```
To graph the data execute the following command. The plot will be saved to the data/plots folder unless specified otherwise using the -o flag:
```
python3 graph.py path/to/csv -o/--out [OUTPUT PNG]
```

## Graph Interpretation
Each experiment will generate one graph consisting of 16 sub-plots which represent the 16 instruction scenarios previously mentioned. Each plot will showcase the results of ITS number of experiments, which by default is 100, with the y-axis showing average cycle count and x-axis showing experiment number. Each experiment produces 2 points: (1) an orange point representing the opposite data and (2) a blue point representing the matching data.

## Findings
The following is an example of a graph generated on an 11th Gen Intel(R) Core(TM) i9-11900K.
![example](../../images/data_effect-example.png "Example of a Data Effect Graph")

As can clearly be seen, there is no notable happenings. It appears as though the value stored has no effect on the slowdown caused from aliasing instructions. As such, unfortunately, it would not be possible to directly gain access to victim data.