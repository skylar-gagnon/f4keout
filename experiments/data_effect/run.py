import os, itertools, argparse
import scipy.stats as stats
import numpy as np
import pandas as pd
from datetime import datetime
from tqdm import tqdm

def read_data(filename):
    data_readings = []
    i = 0
    with open(f"{filename}", "r") as f:
        for line in f:
            data_readings.append(int(line))
    return data_readings

def remove_outliers(data, threshold=1.5):
    """Removes outliers from the data using the IQR method."""
    if len(data) == 0:
        return data
    q1 = np.percentile(data, 25)
    q3 = np.percentile(data, 75)
    iqr = q3 - q1
    lower_bound = q1 - threshold * iqr
    upper_bound = q3 + threshold * iqr
    return [x for x in data if lower_bound <= x <= upper_bound]

def process(lm):
    lm_avg = stats.tmean(remove_outliers(lm))
    return lm_avg

#! --- Run Tests --- !#
timestamp = datetime.now()
timestamp_data = timestamp.strftime('%d') + '_' + timestamp.strftime('%m') + '_' + timestamp.strftime('%Y') + '_' + timestamp.strftime('%H:%M:%S')
default_name = f"data/csvs/{timestamp_data}.csv"

parser = argparse.ArgumentParser()
parser.add_argument('-i', '--its', default=100, type=int)
parser.add_argument('-o', '--out', default=default_name)
args = parser.parse_args()

## Setup for data collection
os.makedirs('data/tmp', exist_ok=True)
os.makedirs('data/plots', exist_ok=True)
os.makedirs('data/csvs', exist_ok=True)
os.system("gcc -lpthread -w -O0 -o test contention.c")

## Collect Data
scenario_options = ['f', 'r', 'w', 'm']
data_options = [('F2', '0D', 'diff'), ('0D', '0D', 'same')] # vic and att have diff data, vs vic and att have same data
all_cases = [scenario_options, scenario_options, data_options]
data = pd.DataFrame(columns=["vic", "att", "data", "lm_avg"])
for _ in tqdm(range(args.its)):
    for vic, att, data_val in itertools.product(*all_cases): # Full sweep loop
        os.system(f"./test {vic} {att} {data_val[0]} {data_val[1]}> data/tmp/{vic}-{att}")
        readings = read_data(f'data/tmp/{vic}-{att}')
        lm_avg= process(readings)
        data = pd.concat([data, pd.DataFrame([[vic, att, data_val[2], lm_avg]], columns=data.columns)], ignore_index=True) # appending row of data

os.system("rm test")

# ## Saving / Graphing
data.to_csv(args.out)
print(args.out)