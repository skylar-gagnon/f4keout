import argparse
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def parse_data(data, scenarios):
    separated_data = []
    for inst in scenarios:
        separated_data.append(data.loc[(data['inst'] == inst)])
    return separated_data

def heat_map(data, name):
    # Create a 16x16 grid
    grid = np.zeros((16, 16*16))

    # Populate the grid with latency values
    for i, row in data.iterrows():
        latency = row['avg']
        row_idx = (i >> 8) & 0xF  # High nibble for row
        col_idx = i & 0xFF        # Low byte for column
        grid[row_idx, col_idx] = latency

    # Plot the heatmap
    plt.imshow(grid, cmap='hot', interpolation='nearest', aspect='auto', extent=[0, 256, 16, 0])
    plt.gca().invert_yaxis()
    plt.colorbar(orientation='horizontal', label='Latency')

    plt.title('Latency Heatmap')
    plt.tight_layout()
    plt.savefig(f'data/plots/{name}_hm.png')
    plt.clf()

def freq_vs_cycles_graph(data, name):
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 6))

    # Plot Cycles
    ax1.scatter(range(len(data)), data['avg'].tolist(), marker='.', color='b', label='Cycle Count')
    ax1.set_ylabel('Cycles')

    # Plot Freqs
    ax2.scatter(range(len(data)), data['freq'].tolist(), marker='.', color='r', label='Freq')
    ax2.set_ylabel('Freq')

    # Save Plots
    plt.tight_layout()
    plt.savefig(f'data/plots/{name}.png')
    plt.clf()

parser = argparse.ArgumentParser()
parser.add_argument('filename')
args = parser.parse_args()
scenarios = ['r', 'w']
sep_data = parse_data(pd.read_csv(args.filename), scenarios)
for i, case in enumerate(scenarios):
    heat_map(sep_data[i], case)
    freq_vs_cycles_graph(sep_data[i], case)