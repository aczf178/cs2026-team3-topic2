# Import python packages
import pandas as pd
import matplotlib.pyplot as plt

# Read in the cleansed data
df = pd.read_csv("cleansed_data.csv")

# Question: Do larger-magnitude earthquakes have higher RMS travel-time residuals?
#  In order to understand the data I will first plot the magnitude vs RMS travel-time residuals to see if there is any correlation between the two variables.
#Used AI
plt.figure(figsize=(10, 6))
plt.scatter(df["mag"], df["rms"], alpha=0.5, edgecolors="none")
plt.xlabel("Earthquake Magnitude")
plt.ylabel("RMS Travel-Time Residual")
plt.title("Magnitude vs RMS Travel-Time Residual")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()

'''
rms is the root mean square of the travel-time residuals for the earthquake. It is a measure of how well the observed travel times match the predicted travel times based on the earthquake's location and origin time. 
A lower rms value indicates a better fit between the observed and predicted travel times, while a higher rms value indicates a poorer fit.
Lower magnitude earthquakes tend to have bigger range of RMS.
For example, earthquakes with magnitude less than or equal to 5 has rms between 0.2 to 1.8, range is 1.6
Whereas earthquakes with magnitude between 7 and 8 has rms between 0.5 to 1.5, range is 1
Let's dive into a bit further with lower earthquake magnitude, and find out why the range is bigger
To answer my initial question, no. The larger the magnitudes do not have larger rms
'''

# Filter the data for earthquakes with magnitude less than or equal to 5
low_mag_df = df[df["mag"] <= 5]

#Is it because the depth of earthquake?
plt.figure(figsize=(10, 6))
plt.scatter(low_mag_df["depth"], low_mag_df["rms"], alpha=0.5, edgecolors="none")
plt.xlabel("Earthquake Depth")
plt.ylabel("RMS Travel-Time Residual")
plt.title("Earthquake Depth vs RMS Travel-Time Residual")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()
'''
We can see that Earthquake depth range between 300 to 700 have rms ranged between 1 to 1.25
Earthquake with depth range less than or equal to 100, has large rms
so for now we know that lower depths and lower magnitudes tend to have high rms
'''


