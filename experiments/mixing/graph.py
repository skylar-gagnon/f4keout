import argparse
import matplotlib.pyplot as plt
import pandas as pd

def parse_data(data):
    options = ['f', 'r', 'w', 'm']
    separated_data = []
    for vic in options:
        for att in options:
            separated_data.append(data.loc[(data['vic'] == vic ) & (data['att'] == att)])
    return separated_data

def graph_all(data, name):
    addrs = [n for n in range(0x123, 0x31123, 0x01000)]
    # Create a figure with a 4x4 grid of subplots
    fig, axes = plt.subplots(4, 4, figsize=(15, 15))
    separated_data = parse_data(data)
    for idx, scenario_data in enumerate(separated_data):
        ax = axes[idx // 4, idx % 4]

        ax.scatter(addrs, scenario_data['diff_avg'].values, label='Diff', color='blue', linestyle='dotted')
        ax.scatter(addrs, scenario_data['lm_avg'], label='4k Aliasing', color='orange', linestyle='dotted')

        hex_labels = [hex(addr) for addr in addrs]  # Format as hex (e.g., 0x1000)
        ax.set_xticks(addrs)
        ax.set_xticklabels(hex_labels, rotation=90)  # Rotate labels for better 

    # Add overarching row and column labels
    row_labels = ["Victim Flush", "Victim Read", "Victim Write", "Victim Mixed"]
    col_labels = ["Attacker Flush", "Attacker Read", "Attacker Write", "Attacker Mixed"]

    for ax, col_label in zip(axes[0], col_labels):
        ax.set_title(col_label, pad=30, fontsize=14)

    for ax, row_label in zip(axes[:, 0], row_labels):
        ax.set_ylabel(row_label, rotation="vertical", labelpad=40, fontsize=14, va='center')

    # Add common x-axis and y-axis labels
    fig.text(0.5, 0.04, "Offset", ha="center", fontsize=14)

    # Adjust layout
    plt.tight_layout(rect=[0.05, 0.05, 1, 0.95])
    plt.savefig(name)

parser = argparse.ArgumentParser()
parser.add_argument('filename')
parser.add_argument('-o', '--out', default="data/plots/mixing.png")
args = parser.parse_args()

data = pd.read_csv(args.filename)
graph_all(data, args.out)