### Import python packages ###
import pandas as pd
import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import cartopy.feature as cfeature

### Read in the cleansed data ###
df = pd.read_csv("data/cleansed_data.csv")

'''
Question: Does the earthquake's geographical location and station location influence the earthquake arrival time prediction?

Use logitude and latitude to plot a heatmap.

nst is the total number of stations used to determine the location
dmin is the distance (in degrees) to the nearest station
gap	is the largest angle gap (in degrees) between stations around the epicenter

'''

### 1. Visualise the earthquakes ###
# Plot heat map on top of the japan map
# Used AI - Prompt: Plot a earthquake heatmap using the dataset and also show the japan region.
location_df = df.dropna(
    subset=["longitude", "latitude"]
)

fig = plt.figure(figsize=(8, 8))
ax = plt.axes(projection=ccrs.PlateCarree())
ax.set_extent([122, 154, 24, 46], crs=ccrs.PlateCarree())

ax.add_feature(cfeature.LAND, facecolor="#f2f2f2")
ax.add_feature(cfeature.OCEAN, facecolor="#e8f4fa")

heatmap = ax.hist2d(
    location_df["longitude"],
    location_df["latitude"],
    bins=100,
    cmap="coolwarm",
    cmin=1,
    alpha=0.75,
    transform=ccrs.PlateCarree()
)

ax.coastlines()
ax.add_feature(cfeature.BORDERS, linestyle=":")
fig.colorbar(heatmap[3], ax=ax, label="Number of Earthquakes")
ax.set_title("Earthquake Location Heatmap")
plt.tight_layout()
plt.show()
'''
Comments:
The map actually shows that the center of earthquakes are not in Japan, are actually from oceans
nearby.
'''

### 2. Visualise the earthquakes ###
# plot charts for nst vs rms, dmin vs rms, gap vs rms
# I would like to see whether location related columns would affect rms
# Use AI - Prompt:
'''
Create code for a facet scatter plot, for nst vs rms, dmin vs rms, gap vs rms vertically one by one
Also show the trend lines for median and mean.
'''
features = ["nst", "dmin", "gap"]
features_name = [
    "Total number of stations used to determine the location",
    "Distance (in degrees) to the nearest station",
    "Largest angle gap (in degrees) between stations around the epicenter",
]

fig, axes = plt.subplots(3, 1, figsize=(5, 9), sharey=True)

for ax, column, col_name in zip(axes.flat, features, features_name):
    plot_df = df.dropna(subset=[column, "rms"])

    ax.scatter(
        plot_df[column],
        plot_df["rms"],
        alpha=0.5,
        edgecolors="none",
    )

    binned = plot_df.assign(
        x_bin=pd.cut(plot_df[column], bins=20)
    ).groupby("x_bin", observed=True).agg(
        mean_x=(column, "mean"),
        mean_rms=("rms", "mean"),
        median_rms=("rms", "median"),
    ).dropna()

    ax.plot(
        binned["mean_x"],
        binned["mean_rms"],
        color="red",
        linewidth=2,
        marker="o",
        markersize=4,
        label="Mean RMS trend",
    )
    ax.plot(
        binned["mean_x"],
        binned["median_rms"],
        color="blue",
        linewidth=2,
        marker="o",
        markersize=4,
        label="Median RMS trend",
    )

    ax.set_xlabel(col_name)
    ax.set_ylabel("RMS Travel-Time Residual")
    ax.set_title(f"{column} vs RMS")
    ax.grid(alpha=0.3)
    ax.legend()

fig.tight_layout()
plt.show()

'''
Comments:

number of stations vs rms:
Slightly downward trend from 0 to 200, upwards from 250 onwards.
Use between 200 and 250 stations to determine locations could provide better estimate of earthquake arrival time.

distance to the nearest station vs rms:
More than 5 degrees are quite fluctuated.
May not want too far/near to the station, 2.5 degree is ideal.

gap vs rms:
Very minor positive correlation between gap and earthquake arrival time when gap is greater than 75 degrees.
'''



