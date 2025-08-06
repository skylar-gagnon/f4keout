import argparse
from scipy.optimize import curve_fit
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

#! --- Small class for Measurements --- !#
def fit_func(x, x0, y0, k1, k2):
    return np.piecewise(x, [x < x0, x >= x0], [lambda x:k1*x + y0 - k1*x0, lambda x:k2*x + y0 - k2*x0])

def parse_data(data):
    options = ['r', 'w']
    separated_data = []
    for vic in options:
        for att in options:
            separated_data.append(data.loc[(data['vic'] == vic ) & (data['att'] == att)])
    return separated_data

def graph(data, out):
    max_size = int(len(data) / 4) + 1
    x_axis = [n for n in range(1, max_size)]

    # Create a figure with a 4x4 grid of subplots
    fig, axes = plt.subplots(2, 2, figsize=(15, 15))
    separated_data = parse_data(data)
    for idx, scenario_data in enumerate(separated_data):
        ax = axes[idx // 2, idx % 2]
        opt, _ = curve_fit(fit_func, x_axis, scenario_data['latency_diff'].values)
        ax.scatter(x_axis, scenario_data['latency_diff'].values, label='Diff', color='red', linestyle='dotted')
        ax.plot(x_axis, [fit_func(n, opt[0], opt[1], opt[2], opt[3]) for n in x_axis], color='blue')


    # Add overarching row and column labels
    row_labels = ["Victim Read", "Victim Write"]
    col_labels = ["Attacker Read", "Attacker Write"]

    for ax, col_label in zip(axes[0], col_labels):
        ax.set_title(col_label, pad=30, fontsize=14)

    for ax, row_label in zip(axes[:, 0], row_labels):
        ax.set_ylabel(row_label, rotation="vertical", labelpad=40, fontsize=14, va='center')

    fig.text(0.5, 0.04, "Block Size", ha="center", fontsize=14)

    # Adjust layout
    plt.tight_layout(rect=[0.05, 0.05, 1, 0.95])
    plt.savefig(out)


#! --- Run Tests --- !#
parser = argparse.ArgumentParser()
parser.add_argument('filename')
parser.add_argument('-o', '--out', default="data/plots/block_size.png")
args = parser.parse_args()

data = pd.read_csv(args.filename)
graph(data, args.out)