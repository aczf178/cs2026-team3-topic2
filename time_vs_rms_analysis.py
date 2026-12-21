
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import seaborn as sns

# Read the dataset
df = pd.read_csv("data/cleansed_data.csv")

# Convert time to datetime
df['time'] = pd.to_datetime(df['time'])

# Remove rows with missing values
df = df.dropna(subset=['time', 'rms'])

# Convert dates to numerical values for LOWESS
df['time_num'] = mdates.date2num(df['time'])

plt.figure(figsize=(7, 3))

# Add LOESS smoothing
sns.regplot(data=df,
            x='time_num',
            y='rms',
            scatter=True,
            lowess=True,
            color='steelblue',
            line_kws={'linewidth': 2, 'zorder': 3},
            scatter_kws={'alpha': 0.3,
                         'edgecolor': 'white',
                         's': 20,
                         'zorder': 2})

plt.xlabel('Time')
plt.ylabel('RMS (seconds)')
plt.title('The more time passes, the less is the error value')

# Format X-axis as dates
ax = plt.gca()
ax.xaxis_date()
ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))

# Add grid
plt.grid(color='lightgrey', linestyle='-', zorder=1)

# Remove the box and ticks
ax.spines[['top', 'right', 'left', 'bottom']].set_visible(False)
ax.tick_params(length=0)

plt.xticks(rotation=30)

plt.tight_layout()
plt.show()
