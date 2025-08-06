# Utility Scripts
Scripts in order to configure hardware settings.

## Change Governors
Changes governors to selected state for a range of selected CPUs, then prints the governor state for all CPUs for validation. 

Requires the cpufrequtils library, which can be installed with the following command:
```
sudo apt install cpufrequtils
```

Usage:
```
sudo ./change_governors.sh [CPU LOWER] [CPU UPPER] [GOVERNOR]
```

Example:
```
sudo ./change_governors.sh 0 3 performance
```
This will set cores 0-3's governors to performance.