# Non-Temporal
This experiment is designed to test if the aliasing effect can still be observed with non-temporal instructions, as those instruction types do not cache data. This would therfore give insight on where the aliasing effect is occuring. If there is no observable aliasing effect with non-temporal instructions, it is possible the slow-down is occuring within the cache and therefore does not cause a slow-down when data in uncached. Otherwise, it is probable the slow-down is occuring within other microarchitectural buffers such as the Memory Order Buffer (MOB). To test this, the contention experiment is performed, however the possible instruction types are standard read, standard write, non-temporal read, and non-temporal write.

## How to Run
After updating the contention.c program with the proper cores, run the experiment by executing the following command. This will generate a CSV file named after the start time of the experiment in the created data/csvs directory, unless specified otherwise. The -i and -o flag are both optional:
```
python3 run.py -n/--its [NUM EXPERIMENTS] -o/--out [OUTPUT CSV]
```
To graph the data execute the following command. The plot will be saved to data/plots/non_temporal.png unless specified otherwise using the -o flag:
```
python3 graph.py path/to/csv -o/--out [OUTPUT PNG]
```

## Graph Interpretation
Each experiment will generate one graph consisting of 16 sub-plots which represent the 16 instruction scenarios previously mentioned. Each plot will showcase the results of ITS number of experiments, which by default is 100, with the y-axis showing average cycle count and x-axis showing experiment number. Each experiment produces 3 points: (1) an orange point representing the aliasing instruction's cycle count, (2) a blue point representing the non-aliasing instruction's cycle count, and (3) a red point representing the mid-point between the two.

## Findings
The following is an example of a graph generated on an 11th Gen Intel(R) Core(TM) i9-11900K.
![example](../../images/non_temporal-example.png "Example of a Non-Temporal Graph")

The 2x2 square of scenarios in the top left corner show the standard case, using normal temporal instructions, which show clear contention in all four scenarios. Interestingly, when the Attacker is performing non-temporal writes there is no clear difference between the aliasing and non-aliasing instructions. This could be because the difference gets lost due to the bottleneck caused by needing to fetch from main memory rather than the cache. Although this does not occur when the Attacker performs a non-temporal read. Besides the attacker non-temporal write instruction, most scenarios behave simarly to the base case. The only exception is the VNW-AW (Victim Non-temporal Write, Attacker Write) which seems to have lost it's otherwise observable contention. The reason for this is undetermined. The only hypothesis that comes to mind is that contention is generated within the MOB for all scenarios except VW-AW in which it is generated within the cache. This would mean there's two sources of bottlenecking. Perhaps as a result of false dependecies (which occur in the MOB) and cache contention (as a result of multiple operations accessing the same cache set concurrently). More exploration would need to be done to confirm this hypothesis or determine the true cause.