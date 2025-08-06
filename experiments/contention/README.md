# Contention
This is the base experiment from which the other experiments were designed. It is a simple experiment that measures the number of cycles a non-aliasing and aliasing memory operation takes. It does this for every operation pairing of the following instructions: (1) read, (2) write, (3) mixed, (4) flush. The mixeed set contains alternating read-write instructions. This gives a total of 16 scenarios which are all tested. Low-effort experimentation can be done by copying this directory and slightly altering the contention.c file by changing register types, instructions, number of instructions, addresses, etc.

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
Each experiment will generate one graph consisting of 16 sub-plots which represent the 16 instruction scenarios previously mentioned. Each plot will showcase the results of ITS number of experiments, which by default is 100, with the y-axis showing average cycle count and x-axis showing experiment number. Each experiment produces 3 points: (1) an orange point representing the aliasing instruction's cycle count, (2) a blue point representing the non-aliasing instruction's cycle count, and (3) a red point representing the mid-point between the two.

## Findings
The following is an example of a graph generated on an 11th Gen Intel(R) Core(TM) i9-11900K.
![example](../../images/contention-example.png "Example of a Contention Graph")

The results of this experiment are interesting as in all scenarios, sans the flush ones, the aliasing instructions are significantly slower than the non-aliasing instructions. In prior works only the Vr-Aw and Vw-Ar scenarios were able to produce this effect. This is thought to be due to the F4kEOUT experiments using a block of 8 parallel instructions for both the attacker and victim, whereas prior works used only 1 instruction for the victim. This is looked at further in the granularity experiments which attempt to replicate the prior work MemJam. Also to be noted is the strange behavior in the attacker-flush scenarios. It appears the mid-point between the aliasing and non-aliasing timings is consistently 600 cycles, however the two individual timings greatly vary (even when increasing the number of measurements taken tenfold to reduce noise). This means the two are typically differentiable, but there is no way of knowing which is which. This is explored further in the flushes experiment.