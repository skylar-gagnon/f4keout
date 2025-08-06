# Mixing
The mixing experiment tests the effects of having a partially aliasing and partially matching instruction blocks. In other words, the instruction blocks contain some addresses which are aliasing (bits [12:0]) and some the are matching (all bits). This experiment requires the Victim and Attacker be operating within the same address space, whereas previous one's did not. It could also be implemented using both a shared address space and a differing one in combination, but the code would need reworking. It tests mixed instruction blocks using a sliding window effect. The Victim and Attacker are running instruction blocks of size 16, with the Victim base address fixed at 0x15123. The Attacker base address begins at 0x00123 and is incremented in every run by 0x01000 until it reaches 0x30123. This means once the Attacker base address reaches 0x05123 the last instruction in the instruction block will access 0x15123 (i.e. the first address of the victim instruction block). Each incrementation thereafter will increase the number of matching addresses by 1 until the attacker reaches the victim's base address 0x15123, after which the number of matching addresses will decrease by 1.

## How to Run
After updating the contention.c program with the proper cores, run the experiment by executing the following command. This will generate a CSV file named after the start time of the experiment in the created data/csvs directory, unless specified otherwise with the -o flag:
```
python3 run.py -o/--out [OUTPUT CSV]
```
To graph the data execute the following command. The plot will be saved to data/plots/mixing.png unless specified otherwise using the -o flag:
```
python3 graph.py path/to/csv -o/--out [OUTPUT PNG]
```

## Graph Interpretation
Each experiment will generate one graph consisting of 16 sub-plots which represent the 16 instruction scenarios (flush/read/write/mixed). Each plot will showcase the results of 48 testing 48 attacker base addresses as previously explained. The y-axis shows the average cycle count over 50,000 measurements adn the x-axis shows the attacker's base address. Each experiment produces 2 points: (1) an orange point representing the aliasing/matching instruction's cycle count and (2) a blue point representing the non-aliasing instruction's cycle count for reference.

## Findings
The following is an example of a graph generated on an 11th Gen Intel(R) Core(TM) i9-11900K.
![example](../../images/mixing-example.png "Example of a Mixing Graph")

The results of this experiment produce these triangle effects for most scenarios. This is not surprising as the cycle count shows clear signs of being proportional to the number of matching addresses in the attacker's instruction block, they both linearly increase/decrease in a matching pattern. However, the direction and magintude of this triangle effect is interesting. It seems triangle is pointed upward in all cases a flush instruction is present, unless both parties are executing flush instructions. In other scenarios it seems the triangle is always pointed down if the victim is reading or similarly if the attacker is writing. If we only look at the central four sceanrios (i.e. the read/write ones) the triangle is only upward pointing in the Victim-Write Attacker-Read scenario. Another intereseting effect is that in both Attacker-Write scenarios the peak of the triangle crosses the non-aliasing reference line and meaning there is some speed-up happening.