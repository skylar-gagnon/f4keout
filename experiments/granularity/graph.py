import argparse
import matplotlib.pyplot as plt
import scipy.stats as stats
import numpy as np
import pandas as pd

COLORS = {
    'd' : 'blue',
    's' : 'green',
    'b' : 'orange',
    'c' : 'red',
    'o' : 'magenta',
    'm' : 'purple',
}

def parse_data(data):
    options = ['r', 'w']
    separated_data = []
    for vic in options:
        for att in options:
            separated_data.append(data.loc[(data['vic'] == vic ) & (data['att'] == att)])
    return separated_data

def graph(data, name, hist):
    fig, axes = plt.subplots(2, 2, figsize=(15, 15))
    separated_data = parse_data(data)
    for idx, scenario_data in enumerate(separated_data):
        ax = axes[idx // 2, idx % 2]
        for _ , run_data in scenario_data.iterrows():
            if hist:
                counts, bins = np.histogram(run_data["measurements"], bins=10)
                ax.stairs(counts, bins, color=COLORS[run_data["offset"]])
            else:
                avg = stats.tmean(run_data["measurements"])
                ax.scatter(run_data["run"], avg, color=COLORS[run_data["offset"]], linestyle="dotted")

    # Add overarching row and column labels
    row_labels = ["Victim Read", "Victim Write"]
    col_labels = ["Attacker Read", "Attacker Write"]

    for ax, col_label in zip(axes[0], col_labels):
        ax.set_title(col_label, pad=30, fontsize=14)

    for ax, row_label in zip(axes[:, 0], row_labels):
        ax.set_ylabel(row_label, rotation="vertical", labelpad=40, fontsize=14, va='center')

    # Adjust layout
    plt.tight_layout(rect=[0.05, 0.05, 1, 0.95])
    plt.savefig(f"data/plots/{name}.png")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument('filename')
    parser.add_argument('-s', '--single', action='store_true', required=False)
    parser.add_argument('-o', '--out', default="contention")
    args = parser.parse_args()

    data = pd.read_json(args.filename)
    graph(data, args.out, args.single)