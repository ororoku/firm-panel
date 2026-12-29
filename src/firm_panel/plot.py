from pathlib import Path

import pandas as pd
from matplotlib.figure import Figure

LABELS = {
    "real_revenue": "Mean real revenue",
    "rd_intensity": "Mean R&D intensity",
}


def save_bar_charts(summary: pd.DataFrame, group_by: str, path: Path) -> None:
    fig = Figure(figsize=(7, 3), layout="constrained")
    for ax, (column, label) in zip(fig.subplots(1, 2), LABELS.items()):
        ax.bar(range(len(summary)), summary[column], tick_label=summary[group_by])
        ax.set_xlabel(group_by)
        ax.set_ylabel(label)
    fig.savefig(path, dpi=200)
