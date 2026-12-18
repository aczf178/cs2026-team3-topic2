# Import python packages
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Folder of this script (outputs go here); shared data is in the repository root
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent

# Read in the cleansed data
df = pd.read_csv(HERE / "resampled_data.csv")

# Extract the km column and store it in the variable distance
# (distance from the epicenter to the nearest named place, in km)
distance = df["km"]

# Extract the rms column and store it in the variable rms
# (root-mean-square travel-time residual, in seconds)
rms = df["rms"]

# Keep only events where both distance and rms are available
# (km is NaN when the place description has no distance)
valid = distance.notna() & rms.notna()
n_dropped = (~valid).sum()
print(f"Plotted events: {valid.sum()}, excluded (missing km or rms): {n_dropped}")

# Plot distance on the x-axis and rms on the y-axis
fig, ax = plt.subplots(figsize=(8, 5), layout="constrained")
ax.scatter(distance[valid], rms[valid], s=5, alpha=0.3, color="tab:blue")

ax.set_xlabel("Distance from nearest named place (km)")
ax.set_ylabel("RMS travel-time residual (s)")
ax.set_title(f"Distance vs. RMS residual (n = {valid.sum()})")
ax.grid(True, alpha=0.3)

# Save the figure and show it
fig.savefig(HERE / "distance_vs_rms.png", dpi=300)
plt.show()
