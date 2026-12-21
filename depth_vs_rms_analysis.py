
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Read the dataset
df = pd.read_csv("data/cleansed_data.csv")

# Remove rows with missing values
df = df.dropna(subset=['depth', 'rms'])

plt.figure(figsize=(7, 3))

# Define colors
depth_color = {
    'Shallow earthquakes': 'steelblue',
    'Deep earthquakes': 'darkorange'
}

# Add LOESS smoothing for shallow earthquakes (0-250 km)
sns.regplot(data=df[(df['depth'] >= 0) & (df['depth'] < 250)],
            x='depth',
            y='rms',
            scatter=True,
            lowess=True,
            color=depth_color['Shallow earthquakes'],
            line_kws={'linewidth': 2, 'zorder': 3},
            scatter_kws={'alpha': 0.3,
                         'edgecolor': 'white',
                         's': 20,
                         'zorder': 2},
            label='Shallow earthquakes (0-250 km)')

# Add LOESS smoothing for deep earthquakes (250+ km)
sns.regplot(data=df[df['depth'] >= 250],
            x='depth',
            y='rms',
            scatter=True,
            lowess=True,
            color=depth_color['Deep earthquakes'],
            line_kws={'linewidth': 2, 'zorder': 3},
            scatter_kws={'alpha': 0.3,
                         'edgecolor': 'white',
                         's': 20,
                         'zorder': 2},
            label='Deep earthquakes (250+ km)')

plt.xlabel('Depth (km)')
plt.ylabel('RMS (seconds)')
plt.title('The depth has no influence on the error value.')
# Add grid
plt.grid(color='lightgrey', linestyle='-', zorder=1)

# Remove the box and ticks
plt.gca().spines[['top', 'right', 'left', 'bottom']].set_visible(False)
plt.gca().tick_params(length=0)

# Add legend
plt.legend(frameon=False)

plt.tight_layout()
plt.show()
