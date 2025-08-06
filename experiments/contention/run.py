import os, itertools, argparse
import scipy.stats as stats
import numpy as np
import pandas as pd
from datetime import datetime
from tqdm import tqdm

#! --- Small class for Measurements --- !#

def read_data(filename):
    data_readings = [[], []]
    i = 0
    with open(f"{filename}", "r") as f:
        for line in f:
            if line.strip() == "|<END>|":
                i += 1
                continue
            data_readings[i].append(int(line))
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

def process(diff, lm):
    diff_avg = stats.tmean(remove_outliers(diff))
    lm_avg = stats.tmean(remove_outliers(lm))
    thresh_avg = (diff_avg + lm_avg) / 2
    return diff_avg, lm_avg, thresh_avg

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
options = ['f', 'r', 'w', 'm']
all_cases = [options, options]
data = pd.DataFrame(columns=["vic", "att", "diff_avg", "lm_avg", "thresh_avg"])
for _ in tqdm(range(args.its)):
    for vic, att in itertools.product(*all_cases): # Full sweep loop
        os.system(f"./test {vic} {att} > data/tmp/{vic}-{att}")
        readings = read_data(f'data/tmp/{vic}-{att}')
        diff_avg, lm_avg, thresh_avg = process(readings[0], readings[1])
        data = pd.concat([data, pd.DataFrame([[vic, att, diff_avg, lm_avg, thresh_avg]], columns=data.columns)], ignore_index=True) # appending row of data

os.system("rm test")

## Saving
print(args.out)
data.to_csv(args.out)