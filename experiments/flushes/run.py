import os, argparse
import scipy.stats as stats
import numpy as np
import pandas as pd
from datetime import datetime
from tqdm import tqdm

def read_data(filename):
    readings = []
    times = []
    with open(f"{filename}", "r") as f:
        for line in f:
            if line.find("OFFSET:") != -1:
                readings.append(times)
                times = []
                continue
            times.append(int(line))
    return readings[1:]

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

def process(times):
    avg = stats.tmean(remove_outliers(times))
    return avg

#! --- Run Tests --- !#

timestamp = datetime.now()
timestamp_data = timestamp.strftime('%d') + '_' + timestamp.strftime('%m') + '_' + timestamp.strftime('%Y') + '_' + timestamp.strftime('%H:%M:%S')
default_name = f"data/csvs/{timestamp_data}.csv"

parser = argparse.ArgumentParser()
parser.add_argument('-o', '--out', default=default_name)
args = parser.parse_args()

## Setup for data collection
os.makedirs('data/tmp', exist_ok=True)
os.makedirs('data/csvs', exist_ok=True)
os.makedirs('data/plots', exist_ok=True)
os.system("gcc -lpthread -w -O0 -o test contention.c")

## Collect Data
options = ['r', 'w']
data = pd.DataFrame(columns=["vic", "addr", "avg"])
for vic in tqdm(options, total=len(options)): 
    os.system(f"./test {vic} > data/tmp/{vic}")
    readings = read_data(f'data/tmp/{vic}')
    avgs = [process(t) for t in readings]
    new_data = {
        'vic' : [vic] * len(avgs),
        'addr' : range(len(avgs)),
        'avg' : avgs
    }
    data = pd.concat([data, pd.DataFrame(new_data)], ignore_index=True) # appending row of data
os.system("rm test")

## Saving / Graphing
data.to_csv(args.out)
print(args.out)