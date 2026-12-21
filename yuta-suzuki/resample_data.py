# Import python packages
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Folder of this script (outputs go here); shared data is in the repository root
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent

# Settings
WINDOW_SIZE_KM = 10   # width of each distance window (km)
RANDOM_STATE = 42     # fixed seed so the resampling is reproducible

# Read in the cleansed data
df = pd.read_csv(ROOT / "cleansed_data.csv")

# Extract the km column and store it in the variable distance
distance = df["km"]
print(f"min distance = {min(distance)}, max distance = {max(distance)}")

# Extract the rms column and store it in the variable rms
rms = df["rms"]

# Keep only events where both distance and rms are available
data = pd.DataFrame({"km": distance, "rms": rms})
n_total = len(data)
data = data.dropna().reset_index(drop=True)
print(f"Events used: {len(data)} (excluded for missing km or rms: {n_total - len(data)})")

# Assign each event to a distance window, e.g. [0, 10), [10, 20), ...
max_edge = (int(data["km"].max()) // WINDOW_SIZE_KM + 1) * WINDOW_SIZE_KM
print(f"max_edge = {max_edge}")
edges = np.arange(0, max_edge + 1, WINDOW_SIZE_KM)
data["window"] = pd.cut(data["km"], bins=edges, right=False)


def plot_counts(counts, title, filename, color):
    """Draw a bar chart of the number of samples in each distance window."""
    fig, ax = plt.subplots(figsize=(10, 5), layout="constrained")
    starts = [interval.left for interval in counts.index]
    ax.bar(starts, counts.values, width=WINDOW_SIZE_KM, align="edge",
           color=color, edgecolor="black", linewidth=0.5)
    ax.set_xlabel(f"Distance from nearest named place (km, {WINDOW_SIZE_KM} km windows)")
    ax.set_ylabel("Number of samples")
    ax.set_title(title)
    ax.set_xlim(edges[0], edges[-1])
    ax.grid(True, axis="y", alpha=0.3)
    fig.savefig(HERE / filename, dpi=300)
    plt.close(fig)


# ---- Step 1: show the sample-size imbalance as numbers ----
counts_before = data["window"].value_counts(sort=False)
print("\nSamples per window (before resampling):")
print(counts_before.to_string())
print(f"\nMax: {counts_before.max()}, Min: {counts_before.min()}, "
      f"Max/Min ratio: {counts_before.max() / counts_before.min():.1f}, "
      f"Coefficient of variation: {counts_before.std() / counts_before.mean():.2f}")

counts_before.rename("n_samples").to_csv(HERE / "window_counts.csv", index_label="window")
plot_counts(counts_before, "Samples per distance window (before resampling)",
            "window_counts_before.png", "tab:blue")

# ---- Step 2: downsample every window to the size of the smallest window ----
# Sampling is without replacement, so no event is duplicated.
# n_per_window = counts_before.min()
n_per_window = 50
resampled = (
    data.groupby("window", observed=True, group_keys=False)
    .sample(n=n_per_window, random_state=RANDOM_STATE)
    .sort_values("km")
    .reset_index(drop=True)
)

counts_after = resampled["window"].value_counts(sort=False)
print(f"\nAfter downsampling: {n_per_window} samples x {len(counts_after)} windows "
      f"= {len(resampled)} events")

# Save the resampled data and the check plot
resampled.to_csv(HERE / "resampled_data.csv", index=False)
plot_counts(counts_after, f"Samples per distance window (after downsampling to n = {n_per_window})",
            "window_counts_after.png", "tab:orange")
