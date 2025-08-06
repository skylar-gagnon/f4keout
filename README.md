# F4kEOUT: A Collection of Experiments Regarding the Effects of 4k Aliasing
This repository contains all experiments conducted to explore the effects of 4k aliasing on current processors (i.e. Intel 11th and 12th gen) as well as multiple rough drafts of various papers and documentations. 

## Requirements
The following is a list of the libraries/packages and their versions that were used during experimentation. These versions are not hard requirements, although bugs may arise if packages are significantly different.

**System Requirements:**
- GCC v11.4.0
- Python v3.10.12

**Python Packages:**
- Pandas v1.3.5
- NumPy v1.21.5
- MatPlotLib v1.21.5
- SciPy v1.8.0
- TQDM v4.57.0

Recommended to make a python virtual environment (but not necessary) and install all packages dependencies using the following commands while at the root of this repo:
```
python -m venv [ENVIRONMENT NAME]
source [ENVIRONMENT NAME]/bin/activate
pip install -r requirements.txt --user
```


## Cache/Aliasing Experiments
Each experiment has it's own usage documentation within their respective directories as well as a more detailed description. **IMPORTANT NOTE:** All experiments are run using a C program, make sure to open the C program and change which processors the two threads are using. They are set using define statements at the top of the program. The processors should be different, but located on the same physical core. This can be checked using `lscpu -ae` which will list all logical processors in the CPU column as well as their respective physical cores in the CORE column. Choose any two CPUs which have the same number in the CORE column.

A brief documentation of all experiments is as follows:

### Address Effect
Sweeps the entire 4k range (i.e. addresses 0x...000 - 0x...FFF) to see if certain addresses incite more or less contention. Additionally checks the effects of using all register types (AL - XMM). Results show a slowdown occurs for the attacker regardless of offset so long as they are accessing the same cache-line as the victim. There does not seem to a difference in contention no matter what address the aliasing occurs at, however a slowdown does occur for all memory operations on the core when a party performs a cross cache-line operation (i.e. the memory being operated on is stored on two cache-lines). Additionally, there may be noticible and regularly occuring lines within the graph, this is a result of the frequency of the CPU as further discussed in the Frequency experiments.

### Block Size
Checks if the number of instructions executed has any impact on the observed contention (i.e. how large the difference is between aliasing and non-aliasing instructions). Both attacker write scenarios appeared to have a linearly increasing relationship where the slope decreases slightly at around 100 instructions. Both attacker read scenarios have a linearly increasing relationship until 100 instructions as while, however afterwards they have a linearly decreasing relationship.

### Contention
Checks the effects of different instruction pairings (includes read, write, mixed, and flush, where mixed is half reads, half writes). Monitors all 16 pairings of victim/attacker instructions. Results show contention in all scenarios except those involving the flush operation. Strangely, when the attacker is performing the flush operation, there is often a noticible difference between aliasing and non-aliasing addresses. However, this difference is sometimes a speed up and sometimes a slowdown. More experiments are performed on this phenomenon in the Flushes directory. Although not implemented within the code, some additional experiments were conducted using this model. Using the CLFLUSHOPT instruction instead of CLFLUSH results in the victim flush scenarios having differentiable contention and removes the consistent differences that occur in the attacker flush scenarios. Changing register type has an effect on which instruction pairings result in contention. This is best described by the following table:

|              |         | *Attacker*                                                   | *Attacker*                                                    |
|--------------|---------|--------------------------------------------------------------|---------------------------------------------------------------|
|              |         | **RAX**                                                      | **AL**                                                        |
| ***Victim*** | **RAX** | Slowdown in all 4 r/w scenarions                             | VR-AR sceario has no contention, VR-AW sceario has a slowdown |
| ***Victim*** | **AL**  | VR-AR sceario has no contention, VR-AW sceario has a speedup | Speedup in all 4 r/w scenarios                                |

### Data Effect
Checks the effects of the victim and attacker loading/storing various data (e.g. same data, opposite data, partially matching data). No effects found.

### Flushes
Same experimental set-up as Contention experiments, but focuses on the attacker flush scenarios. Processes data to determine if there is a higher or lower chance of a slowdown occuring versus a speedup. If so, the flush scenarios would be possible. However, the slowdown/speedups occur at an almost perfectly 50-50 rate. Meaning half of the runs a speedup occurs when an attacker flush aliases with a victim instruction and half the time a slowdown occurs when aliasing, as compared to a non-aliasing instruction.

### Frequency
Monitors both the cycle count of the instructions and the frequency of the core. Results show the two have an indirect relationship and as such frequency changes were determined to be the source of strange readings in the Address Effect experiments, this was confirmed by disabling the Intel P-state driver and setting the frequency to a constant state which removed all strange readings. This findinig was obvious in hindsight as the rdtsc instruction runs on a fixed clock and therefore can be seen as a precise real time clock. When frequecy goes up -> processor speeds up -> instructions execute faster -> less 'cycles' (i.e. less cycles for the rdtsc clock, but same amount of cycles for the cpu clock) and vice-versa.

### Granularity
Checks the granularity at which contention occurs (i.e how many bits must be matching / which bits must be matching for contention to occur). This is a direct recreation of the experiment from MemJam [1]. As such, there are two methods of creating the aliasing effect: (1) the one used throughout all experiments, otherwise can be referred to as the F4kEOUT gadget, and (2) the one presented in the MemJam paper, otherwise can be referred to as the MemJam gadget. Interestingly, the results showcases a number of differences between the two gadgets. On current processors, both are stuck with only cache-line granularity, however only the F4kEOUT gadget creates contention in all r/w scenarios whereas MemJam only works in the VR-AW/VW-AR scenario. Meanwhile on older processors (e.g. Skylake, the one MemJam was initially discovered on), both have word granularity but in different ways. MemJam has contention when having a cache-line conflict and even further contention when having both a cache-line and offset conflict, but only in the VW-AR scenario. F4kEOUT has the same amount of contention when having a cache-line conflict regardless of the offset, however there is also contention when only the offset conflicts and the cache-line doesn't. This means the same granularity can be achieved as MemJam by determining the cache-line and offset separately. Additionaly this can be done in any scenario.

### Mixing
This experiment's original intention was to investigate if prefetching was effecting aliasing, however as a result of a bug the experiment became investigating the results of executing a mix of aliasing and matching (e.g. accessing the exact same memory) instructions. The attacker creates a sliding window so to speak where x number of instructions are aliasing, this window is then moved so there are x - 1 aliasing instructions and 1 matching. Each increment it is moved one to the right until there are 0 aliasing instructions and x matching instructions. The window then continues to increment and has 1 aliasing / x - 1 matching -> 2 aliasing / x - 2 matching -> so on. This had interesting results where some scearios had a peak, while others had a trough (i.e. some looked like an upright triangle and others an upside down triangle). The trough scenarios were typically faster then normal instructions at their peak and slower than normal instructions otherwise. This was strange, but not explored much further. Currently, there is no working explination for this phenomenon.

### Non Temporal
Checks if contention occurs even when executing non-temporal instructions. This was conducted to verify if contention was occuring within the cache or within the Memory Order Buffer (MOB), as prior works disagree / are unsure of the source. Results found the non-temporal instructions still had contention in both attacker read scenarios and potentially have contention in the attacker write scenarios. The attacker write measurements were very noisy, but still appeared to generate contention. It could be argued that this proves contention is not occur within any cache-based mechanism and instead occurs somewhere within the MOB.

### TLB Flush
Completely unimplemented. Meant to check if flushing the victim's TLB entries could give insight as to why slowdowns are occuring. The idea is that flushing the TLB would create more contention as a result of the attacker instructions needing to unnecessarily wait for address resolution to occur on the victim's side. Could also clear attacker's TLB and see what happens.

## References
[1] Ahmad Moghimi, Jan Wichelmann, Thomas Eisenbarth, and Berk Sunar. 2019. Memjam: A false dependency attack against constant-time crypto implementations. International Journal of Parallel Programming 47 (2019), 538–570.