# Import python packages
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Folder of this script (outputs go here); shared data is in the repository root
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent


def plot_correlation(csv_file, label, output_file):
    """Scatter distance vs. rms and draw the extrapolated linear fit as a red line."""
    df = pd.read_csv(csv_file)

    # Extract the distance and rms columns (drop events where either is missing)
    distance = df["km"]
    data = pd.DataFrame({"distance": distance, "rms": df["rms"]}).dropna()
    distance, rms = data["distance"], data["rms"]

    # Correlation coefficient
    r = np.corrcoef(distance, rms)[0, 1]
    print(f"[{label}] n = {len(data)}, correlation coefficient r = {r:.3f}")

    # Fit a straight line: rms = slope * distance + intercept
    slope, intercept = np.polyfit(distance, rms, 1)
    print(f"[{label}] rms = {slope:.5f} * distance + {intercept:.3f}")

    # Extrapolate the line from 0 km to 400 km
    x = np.linspace(0, 300, 100)
    y = slope * x + intercept

    # Plot the scatter with the red line on top
    fig, ax = plt.subplots(figsize=(8, 5), layout="constrained")
    ax.scatter(distance, rms, s=5, alpha=0.3, color="tab:blue", label="Events")
    ax.plot(x, y, color="red", label=f"Least-squares fit ($r^2$ = {r**2:.5f})")
    ax.legend(loc="upper left")

    # Show the correlation coefficient inside the plot
    ax.text(0.97, 0.95, f"Correlation coefficient r = {r:.3f}",
            transform=ax.transAxes, ha="right", va="top", fontsize=12,
            bbox=dict(boxstyle="round", facecolor="white", edgecolor="gray"))
    ax.set_xlabel("Distance from nearest named place (km)")
    ax.set_ylabel("RMS travel-time residual (s)")
    ax.set_title(f"Distance vs. RMS residual, {label} (n = {len(data)}, r = {r:.3f})")
    ax.grid(True, alpha=0.3)

    fig.savefig(HERE / output_file, dpi=300)


# With resampling (same number of samples in every 10 km window)
plot_correlation(HERE / "resampled_data.csv", "resampled", "correlation.png")

# Without resampling (all cleansed data)
plot_correlation(ROOT / "cleansed_data.csv", "not resampled", "correlation_no_resample.png")

plt.show()
