import os, itertools, argparse
import numpy as np
import pandas as pd
from datetime import datetime
from tqdm import tqdm

def read_data(filename):
    data = []
    with open(f"{filename}", "r") as f:
        for line in f:
            data.append(int(line))
    return data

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

#! --- Run Tests --- !#
timestamp = datetime.now()
timestamp_data = timestamp.strftime('%d') + '_' + timestamp.strftime('%m') + '_' + timestamp.strftime('%Y') + '_' + timestamp.strftime('%H:%M:%S')

parser = argparse.ArgumentParser()
parser.add_argument('attack')
parser.add_argument('-i', '--its', default=25, type=int)
parser.add_argument('-o', '--out', default=f"data/csvs/{timestamp_data}.json")
args = parser.parse_args()

## Setup for data collection
os.makedirs('data/tmp', exist_ok=True)
os.makedirs('data/plots', exist_ok=True)
os.makedirs('data/csvs', exist_ok=True)
os.system(f"gcc -lpthread -w -O0 -o test {args.attack}.c")

## Collect Data
scenarios = ['r', 'w']
offsets = ['d', 's', 'b', 'c', 'o', 'm']
all_cases = [scenarios, scenarios]

data = []
for i in tqdm(range(args.its)):
    for vic, att in itertools.product(*all_cases): # Full sweep loop
        for off in offsets:
            os.system(f"./test {vic} {att} {off} > data/tmp/{vic}-{att}")
            run_data = remove_outliers(read_data(f'data/tmp/{vic}-{att}'))
            data.append([i, vic, att, off, run_data])

os.system("rm test")

## Saving / Graphing
data = pd.DataFrame(data, columns=["run", "vic", "att", "offset", "measurements"])
data.to_json(args.out)
print(args.out)