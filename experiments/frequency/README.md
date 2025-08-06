# Frequency
This experiment is designed to observe the frequency of the CPU and the latency of instructions simutaneously. It was designed as a result of noticing strange features within the address effect experiment's heat maps. It does this by measuring the cycle count of a read/write instruction 10,000 times while also monitoring the frequency of the CPU using Intel's MSRs.

## How to Run
There is no need to change the processor within the contention.c file as only one thread is being monitored, however if you wish to validate the phenomenon on other cores, the CPU can be changed in the same manner as other tests. The experiment can be run by executing the following command. This will generate a CSV file named after the start time of the experiment in the created data/csvs directory, unless specified otherwise. The -o flag is optional. Note that this will also require sudo permission in order to access the MSRs necessary to record CPU frequency:
```
python3 run.py -o/--out [OUTPUT CSV]
```
To graph the data execute the following command. The plot will be saved to the data/plots folder:
```
python3 graph.py path/to/csv
```

## Graph Interpretation
Each experiment will generate 4 graphs, two graph for each read/write scenario. The png labeled r/w_hm.png will show a heatmap similar to the address effect experiment, however the x- and y-axis in this heatmap are meaningless. The location of each square is simply a function of which measurement it is. The other figure, labeled r/w.png with show two plots. The upper one (in blue) will show the cycle count vs measurement number and the lower one (in red) wil show the CPU frequecy vs measurement number.

## Findings
The following is an example of a graphs generated on a 12th Gen Intel(R) Core(TM) i9-12900 using the Read data.
![example](../../images/frequency-r_hm-example.png "Example of the Heatmap Figure")
![example](../../images/frequency-r-example.png "Example of Frequency Experiment Graph")

The same phenomenon found in the address effect experiments can be seen present in the heatmap figure even when holding the address constant, this confirms the theory that the high latency areas are a result of measurement number (i.e. time) rather than address. It can also be seen that the Cycles graph is a perfect mirror of the Frequency graph, this means the phenomenon is likely noise due to frequency shifts of the CPU.