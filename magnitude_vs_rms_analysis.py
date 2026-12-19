# Import python packages
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Read in the cleansed data
df = pd.read_csv("cleansed_data.csv")

# Question: Do larger-magnitude earthquakes have higher RMS travel-time residuals?
# In order to understand the data I will first plot the magnitude vs RMS travel-time residuals to see if there is any correlation between the two variables.
# Also maginitude is a log scale, so I would like to both with log and wihout log
# plotted against RMS

#Used AI
df["delog_mag"] = 10 ** df["mag"]

fig, axes = plt.subplots(1, 2, figsize=(15, 4.5), sharey=True)

axes[0].scatter(df["mag"], df["rms"], alpha=0.3, s=12)
axes[0].set_title("With Log")
axes[0].set_xlabel("Earthquake Magnitude")
axes[0].set_ylabel("RMS Travel-Time Residual (s)")

axes[1].scatter(df["delog_mag"], df["rms"], alpha=0.3, s=12)
axes[1].set_title("Without Log")
axes[1].set_xlabel("Earthquake Magnitude")

for ax in axes:
    ax.grid(alpha=0.3)

plt.tight_layout()
plt.show()

'''
Without the log we can see there is an outlier, so we can drop it from the analysis
But let's check for percentiles first
'''
#Check for outliers
df[['delog_mag', 'rms']].describe()
'''
                mag           rms
count  14868.000000  14789.000000
mean       4.808052      0.844720
std        0.375809      0.221057
min        4.500000      0.120000
25%        4.600000      0.700000
50%        4.700000      0.830000
75%        4.900000      0.980000
max        9.100000      1.870000

I can see from the mag column that the max is 9.1 which is higher than the 75th percentile
so I will remove it from the analysis.
Also rms has a max of 1.87, which is also a lot higher than th 75th percentile.

'''
#remove outliers
df = df[df["mag"] <= 8]
df = df[df["rms"]<=1.75]

#magnitude vs rms
plot_df = df.dropna(subset=["mag", "rms"])

mean_rms_by_mag = plot_df.groupby("mag")["rms"].mean()
median_rms_by_mag = plot_df.groupby("mag")["rms"].median()

plt.figure(figsize=(10, 6))
plt.scatter(
    plot_df["mag"],
    plot_df["rms"],
    alpha=0.5,
    edgecolors="none",
    label="Earthquake observations",
)
plt.plot(
    mean_rms_by_mag.index,
    mean_rms_by_mag.values,
    color="red",
    linewidth=2,
    marker="o",
    markersize=4,
    label="Mean RMS",
)
plt.plot(
    median_rms_by_mag.index,
    median_rms_by_mag.values,
    color="blue",
    linewidth=2,
    marker="o",
    markersize=4,
    label="Median RMS",
)

plt.xlabel("Earthquake Magnitude")
plt.ylabel("RMS Travel-Time Residual")
plt.title("Earthquake Magnitude vs RMS Travel-Time Residual")
plt.grid(alpha=0.3)
plt.legend()
plt.tight_layout()
plt.show()
'''
rms is the root mean square of the travel-time residuals for the earthquake. It is a measure of how well the observed travel times match the predicted travel times based on the earthquake's location and origin time. 
A lower rms value indicates a better fit between the observed and predicted travel times, while a higher rms value indicates a poorer fit.

From looking at the graph, when magnitude is less than 7.5,
the rms gives us a horizontal funnel shape, smaller mag gives bigger rms range. bigger mag gives smaller rms range.
However, after 7.5 mag, the rms has a positive relationship, so it may just be rare events? because we only only a few points
so cant's really conclude anything here.
'''
# Maybe the date would have an impact on estimating rms?
# Let's see year vs rms
df["time"] = pd.to_datetime(df["time"], errors="coerce")
df["yr"] = df["time"].dt.year


plt.figure(figsize=(10, 6))
plt.scatter(df["yr"], df["rms"], alpha=0.5, edgecolors="none")
plt.xlabel("Earthquake Year")
plt.ylabel("RMS Travel-Time Residual")
plt.title("Earthquake Year vs RMS Travel-Time Residual")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()

'''
We can see it's not about the year, so is it because of the way of calculation?
'''
# For categorical types, let's do a barchart
mean_rms_by_type = (
    df.dropna(subset=["magType", "rms"])
      .groupby("magType")["rms"]
      .mean()
)

plt.figure(figsize=(10, 6))
plt.bar(mean_rms_by_type.index.astype(str), mean_rms_by_type.values)
plt.xlabel("Magnitude Calculation Method")
plt.ylabel("Mean RMS Travel-Time Residual")
plt.title("Mean RMS by Magnitude Calculation Method")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.show()
# We can see using the ms method gives us a higher average rms

#MagNst vs RMS
plot_df = df.dropna(subset=["magNst", "rms"])

plt.figure(figsize=(10, 6))
plt.scatter(plot_df["magNst"], plot_df["rms"], alpha=0.5, edgecolors="none")

binned = plot_df.assign(
    x_bin=pd.cut(plot_df["magNst"], bins=20)
).groupby("x_bin", observed=True).agg(
    mean_magNst=("magNst", "mean"),
    mean_rms=("rms", "mean")
).dropna()

plt.plot(
    binned["mean_magNst"],
    binned["mean_rms"],
    color="red",
    linewidth=2,
    marker="o",
    markersize=4,
    label="Mean RMS trend",
)

plt.xlabel("Total number of stations used to calculate the magnitude")
plt.ylabel("RMS Travel-Time Residual")
plt.title("No. of stations (magnitude calculation) vs RMS Travel-Time Residual")
plt.grid(alpha=0.3)
plt.legend()
plt.tight_layout()
plt.show()




'''
nst	Total number of stations used to determine the location (not their names; often NaN in older rows)
magNst	Total number of stations used to calculate the magnitude
dmin	Distance (in degrees) to the nearest station, without naming it
gap	Largest angle gap (in degrees) between stations around the epicenter
'''
# plot charts for nst vs rms, magNst vs rms, dmin vs rms, gap vs rms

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
The less number of station used to determine locations, the higher the rms range
The less number of stations used to determine the magnitude, the higher the rms range
The closer the station, the higher the rms range
'''

# Finally let's do a barcharts for number of earthquakes in each year
earthquake_count_by_year = (
    df.dropna(subset=["yr"])
      .groupby("yr")
      .size()
      .reset_index(name="earthquake_count")
      .sort_values("yr")
)

years = earthquake_count_by_year["yr"].to_numpy()
counts = earthquake_count_by_year["earthquake_count"].to_numpy()
trend = np.polyval(np.polyfit(years, counts, 1), years)

plt.figure(figsize=(10, 6))
plt.bar(years, counts, label="Earthquake count")
plt.plot(years, trend, color="red", linewidth=2, label="Linear trend")
plt.xlabel("Year")
plt.ylabel("Number of Earthquakes")
plt.title("Earthquakes per Year")
plt.legend()
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.show()

#Map
location_df = pd.read_csv("cleansed_data.csv").dropna(
    subset=["longitude", "latitude"]
)

plt.figure(figsize=(8, 8))
plt.scatter(
    location_df["longitude"],
    location_df["latitude"],
    s=8,
    alpha=0.5
)
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.title("Earthquake Locations")
plt.axis("equal")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()

import cartopy.crs as ccrs
import cartopy.feature as cfeature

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
The map actually shows that the center of earthquakes are not in Japan, are actually from oceans
nearby. 
Map first
Scatter plots

'''