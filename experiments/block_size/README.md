# Block Size
In prior experiments the instruction block size for F4kEOUT has been held constant at 8, this experiment aims to explore if block size has an effect on the amount of slow-down experienced by aliasing instructions. To do this the experiment is run 300 times starting with a block size of 1. Each run will increase the blocksize by 1 while also making the newly added instruction access a different aliasing address. This is done similar to how the standard instruction block has been constructioned where an offset of 0x1000 * RUN NUMBER is added to the address being accessed. For example run 1 will consist of:
```
mov %%r14, 0x0000(%0)
```
But run 5 will consist of:
```
mov %%r14, 0x0000(%0)
mov %%r14, 0x1000(%0)
mov %%r14, 0x2000(%0)
mov %%r14, 0x3000(%0)
mov %%r14, 0x4000(%0)
```
The measured time in this experiment is additionally divided by the number of instructions in that run, so if block size has no effect, we would expect to find a mostly straight line.

## How to Run
After updating the contention.c program with the proper cores, run the experiment by executing the following command. This will generate a CSV file named after the start time of the experiment in the created data/csvs directory, unless specified otherwise. The -m (default of 300) and -o flag are both optional:
```
python3 run.py -m/--max [MAX BLOCK SIZE] -o/--out [OUTPUT CSV]
```
To graph the data execute the following command. The plot will be saved to data/plots/num_instructions.png unless specified otherwise using the -o flag:
```
python3 graph.py path/to/csv -o/--out [OUTPUT PNG]
```

## Graph Interpretation
Each experiment will generate one graph consisting of 4 sub-plots which represent the 4 r/w scenarios. Each plot will showcase the results of MAX number of experiments, which by default is 300. The y-axis shows the difference between the non-aliasing and aliasing instructions divided by the number of instructions within the block, i.e. (aliasing - nonaliasing) / block_size. The x-axis shows the number of instructions within a block. The red dots represent the actual measurements, whereas the blue line shows a line of best fit. Note that this line doesn't always work great, as I am fairly unfamiliar with creating best fit graphs.

## Findings
The following is an example of a graph generated on an 11th Gen Intel(R) Core(TM) i9-11900K.
![example](../../images/block_size-example.png "Example of a Block Size Graph")

In all four scenarios there is clearly an optimal point that can get up to roughly 10 extra cycles of contention per instruction in the Attacker write case, and roughly 2 in the Attacker read case. Interestingly these peaks all occur at around 75-100 instructions after which there appears to be a convergence a a lower contention per instruction ratio. This might have to do with the size of a microarchitectural buffer, such as the Memory Order Buffer or the Reorder Buffer. Further exploration would need to be conducted to determine the actual source though. It is also interesting the the attacker seems to contribute the peak latency (around 10 for both writes and around 2 for both read scenarios) and the victim contributes shape (slower decline post-peak for both reads and faster decline post-peak for both writes). As it is unlikely a victim would have this many concurrent accesses, I also want to zoom in on the first 10.

The following is an example of a graph generated on an 11th Gen Intel(R) Core(TM) i9-11900K.
![example](../../images/block_size-10-example.png "Example of a Block Size (max=10) Graph")

Upon zooming in, it is clear there needs to be at least 5 or so instructions to observe contention at all in any of the scenarios.