### Import python packages ###
import pandas as pd
import matplotlib.pyplot as plt

### Read in the cleansed data ###
df = pd.read_csv("data/cleansed_data.csv")
df.shape # (14868, 20) current data shape

'''
Question: Does earthquake magnitude influence earthquake arrival time prediction?

rms is the root mean square of the travel-time residuals for the earthquake. 
It is a measure of how well the observed travel times match the predicted travel times based on the earthquake's location and origin time. 
A lower rms value indicates a better fit between the observed and predicted travel times, while a higher rms value indicates a poorer fit.

magnitude is a log scale value.
magnitude is the earthquake energy released.
magNst is the total number of stations used to calculate the magnitude
'''

# In order to understand the data I will first plot the magnitude vs RMS to see if there is any correlation between the two variables.
# Also maginitude is a log scale, so I would like to both with log and without log
# Used AI, prompt: remove the log from the magnitude column in df
df["delog_mag"] = 10 ** df["mag"] # remove log from magnitude

# Used AI, prompt: generate python code to plot a scatter chart for df["mag"] vs df["rms"]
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
Comments:
Without the log we can see there is an outlier, so we can drop it from the analysis
But let's check for percentiles first
'''
# Check for outliers
df[['mag','delog_mag', 'rms']].describe()
'''
                mag     delog_mag           rms
count  14868.000000  1.486800e+04  14789.000000
mean       4.808052  2.475585e+05      0.844720
std        0.375809  1.039851e+07      0.221057
min        4.500000  3.162278e+04      0.120000
25%        4.600000  3.981072e+04      0.700000
50%        4.700000  5.011872e+04      0.830000
75%        4.900000  7.943282e+04      0.980000
max        9.100000  1.258925e+09      1.870000

Comments:
I can see from the mag column that the max is 9.1 which is higher than the 75th percentile.
so I shall remove it from the analysis.
Also rms has a max of 1.87, which is also a lot higher than th 75th percentile.
I think AI has provided the wrong way to delog. maximum delog_mag value of approximately 
1.26× 10, while the original magnitude maximum was only 9.1.
I will just stick with the normal magnitude column
'''
#remove outliers
df = df[df["mag"] <= 7.5] # inspecting the chart, it seems 7.5 is a good cutoff point
df.shape # (14863, 20)

df = df[df["rms"]<=1.75] # similar to rms
df.shape # (14783, 20)


### Analysis 1: magnitude vs rms ###
# Use AI, prompt: 
'''generate python code to plot a scatter chart for df["mag"] vs df["rms"]. Also include
the mean and median trend lines on chart.
'''
# After dropping outliers, let's see the correlation between magnitude and rms

plot_df = df[["mag", "rms"]]
# I would like to plot both the mean and median lines on the scatter plot
# So if we could identify some trends if possible
mean_rms_by_mag = plot_df.groupby("mag")["rms"].mean()
median_rms_by_mag = plot_df.groupby("mag")["rms"].median()

plt.figure(figsize=(6, 4))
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
From looking at the graph
We can see the median and mean rms are quite stable when magnitude is below 6.
After M6, the trend line seems quite fluctuated, however the number of samples are not sufficiemt
to conclude this.
Also the the scatter plot shows a horizontal funnel shape, which can mean that the smaller the 
magnitude, the range of estimation is higher. But the average is stable.
'''

### Analysis 2: magnitude calculation method vs average rms ###
# Used AI, prompt: generate python to plot a barchart of average rms group by magType
# Let's see whether the magnitude mathod used would affect the rms
# For categorical types, we should do a barchart
# First calculate the average rms by magType
mean_rms_by_type = (
    df.dropna(subset=["magType", "rms"])
      .groupby("magType")["rms"]
      .mean()
)

mean_rms_by_type = mean_rms_by_type.sort_values() # sort the bars
plt.figure(figsize=(10, 6))
plt.bar(mean_rms_by_type.index.astype(str), mean_rms_by_type.values)
plt.xlabel("Magnitude Calculation Method")
plt.ylabel("Mean RMS Travel-Time Residual")
plt.title("Mean RMS by Magnitude Calculation Method")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.show()
'''
Comments:
From the barchart, we can see that method ml provide an average of 0.75 rms.
Whereas method ms gives an average of 1.1 rms.
So would could say that ml privde better precision.
'''

### Analysis 3: Number of stations used for magnitude calculation vs rms ###
# This is good-to-have analysis
# I want to see whether the number of station would affect rms
# MagNst vs RMS
plot_df = df.dropna(subset=["magNst", "rms"])

plt.figure(figsize=(6, 4))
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
We can a minor negative relationship, more stations used, better precision. But this is very minor.
'''