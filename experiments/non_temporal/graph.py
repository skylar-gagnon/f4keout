import argparse
import matplotlib.pyplot as plt
import pandas as pd

def parse_data(data):
    options = ['r', 'w', 'j', 'm']
    separated_data = []
    for vic in options:
        for att in options:
            separated_data.append(data.loc[(data['vic'] == vic ) & (data['att'] == att)])
    return separated_data

def graph_all(data, name):
    # Create a figure with a 4x4 grid of subplots
    fig, axes = plt.subplots(4, 4, figsize=(15, 15))
    separated_data = parse_data(data)
    for idx, scenario_data in enumerate(separated_data):
        ax = axes[idx // 4, idx % 4]
        x_axis = [n for n in range(len(scenario_data['diff_avg']))]

        ax.scatter(x_axis, scenario_data['diff_avg'].values, label='Diff', color='blue', linestyle='dotted')
        ax.scatter(x_axis, scenario_data['lm_avg'], label='4k Aliasing', color='orange', linestyle='dotted')
        ax.scatter(x_axis, scenario_data['thresh_avg'], label='Thresh', color='red', linestyle='dotted')

    # Add overarching row and column labels
    row_labels = ["Victim Read", "Victim Write", "Victim NT Read", "Victim NT Write"]
    col_labels = ["Attacker Read", "Attacker Write", "Attacker NT Read", "Attacker NT Write"]

    for ax, col_label in zip(axes[0], col_labels):
        ax.set_title(col_label, pad=30, fontsize=14)

    for ax, row_label in zip(axes[:, 0], row_labels):
        ax.set_ylabel(row_label, rotation="vertical", labelpad=40, fontsize=14, va='center')

    # Adjust layout
    plt.tight_layout(rect=[0.05, 0.05, 1, 0.95])
    plt.savefig(name)


#! --- Run Tests --- !#
parser = argparse.ArgumentParser()
parser.add_argument('filename')
parser.add_argument('-o', '--out', default="data/plots/non_temporal.png")
args = parser.parse_args()

data = pd.read_csv(args.filename)
graph_all(data, args.out)