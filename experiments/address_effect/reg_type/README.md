# Address Effect: Register Type
This experiment operates similarly to the address effect experiment. It will sweep addresses 0x...00 - 0x...FF to see if certain addresses incite more or less contention. This will record data from two attacker addresses, one held constant throughout the sweep and one that is always aliasing with the victim address. This experiment allows you to select which register type is used (al, ax, eax, rax, xmm).

## How to Run
After updating the contention.c program with the proper cores, run the experiment by executing the following command. This will generate a CSV file named after the register type in the created data/csvs directory:
```
python3 run.py [REGISTER TYPE]
```
To graph the data execute the following command. If the const flag is used, the constant address data will be plotted, otherwise the aliasing data will be plotted:
```
python3 graph.py [REGISTER TYPE] [OPTIONAL: -c/--const]
```

## Graph Interpretation
Each experiment will generate 4 graphs, a graph for each read/write scenario. These can be found in the generated data/plots directory and are labeled Vx-Ay, where x and y represent the victim and attacker operation respectively.

## Findings
The following is an example of the graphs generated on an 11th Gen Intel(R) Core(TM) i9-11900K using the Vw-Ar aliasing data for the RAX register and XMM register.

![example](../../../images/address_effect-reg_type-exampleRAX.png "Example of a Vw-Ar RAX Graph")
![example](../../../images/address_effect-reg_type-exampleXMM.png "Example of a Vw-Ar XMM Graph")

This experiment was used to confirm the slow-down occuring at the end of every cache-line was in fact from data being split between mutliple cache-lines. The RAX slow down occurs from 0x39-0x3F, 0x79-7F, 0xB9-BF, and 0xF9-0xFF. This is at the end of the four cache-lines swept, specifically when the offset (bits [5:0]) is greater than 56. In other words, when there is less than 8 bytes remaining in the cache-line which happens to be the size of an RAX register. This lead to the theory the slow-down was a result of multi-cache-line accesses. By testing the other register sizes we can confirm. For example also shown is the XMM plot and there are clear slow-downs occuring from 0x31-0x3F, 0x71-7F, 0xB1-BF, and 0xF1-0xFF when the offset is greater than 48 (i.e. when less than 16B remain). This is exactly as expected, and can also be seen occuring at for other register types except for the AL type as it only accesses 1 Byte at a time and can therefore not access multiple lines.