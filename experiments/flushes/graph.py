import argparse
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def parse_data(data):
    options = ['r', 'w']
    separated_data = []
    for vic in options:
        separated_data.append(data.loc[(data['vic'] == vic )])
    return separated_data

def scatter_plot(ax, data):
    ax.scatter(data['addr'].tolist(), data['avg'].tolist(), marker='.', color='b')
    ax.set_xlabel('Address')
    ax.set_ylabel('Latency')

def heat_map(ax, data):
    grid = np.zeros((64, 64))

    for _, row in data.iterrows():
        addr = row['addr']
        latency = row['avg']
        row_idx = (addr >> 6)
        col_idx = addr & 0x3F
        grid[row_idx, col_idx] = latency

    grid[63, 63] = grid[63, 62]
    # Plot the heatmap
    im = ax.imshow(grid, cmap='hot', interpolation='nearest', aspect='auto', extent=[0, 64, 64, 0])
    ax.invert_yaxis()

    ax.set_xlabel('Cache Line Offset')
    ax.set_ylabel('Cache Set')

    return im

def make_fig(sep_data, out):
    fig, axes = plt.subplots(2, 2, figsize=(10, 8))
    fig.text(0.30, 0.95, 'Victim Read', ha='center', va='center', fontsize=12)
    fig.text(0.80, 0.95, 'Victim Write', ha='center', va='center', fontsize=12)

    im = heat_map(axes[0, 0], sep_data[0])
    fig.colorbar(im, ax=axes[0,0], orientation='horizontal', label='Latency')
    im = heat_map(axes[0, 1], sep_data[1])
    fig.colorbar(im, ax=axes[0,1], orientation='horizontal', label='Latency')

    scatter_plot(axes[1, 0], sep_data[0])
    scatter_plot(axes[1, 1], sep_data[1])

    plt.tight_layout()
    plt.subplots_adjust(top=0.9)
    plt.savefig(out)

parser = argparse.ArgumentParser()
parser.add_argument('filename')
parser.add_argument('-o', '--out', default='data/plots/flushes.png')
args = parser.parse_args()

sep_data = parse_data(pd.read_csv(args.filename))
make_fig(sep_data, args.out)