'''
Data Cleansing
'''

### Import python packages ###
import pandas as pd

### Read the csv ###
df = pd.read_csv("data/data.csv") #source from lecture note

### Check the data ###
df.shape # (16792, 22)
df.info() # check data types
'''
<class 'pandas.DataFrame'>
RangeIndex: 16792 entries, 0 to 16791
Data columns (total 22 columns):
 #   Column           Non-Null Count  Dtype  
---  ------           --------------  -----  
 0   time             16792 non-null  str    
 1   latitude         16792 non-null  float64
 2   longitude        16792 non-null  float64
 3   depth            16792 non-null  float64
 4   mag              16792 non-null  float64
 5   magType          16792 non-null  str    
 6   nst              11540 non-null  float64
 7   gap              15411 non-null  float64
 8   dmin             7344 non-null   float64
 9   rms              16702 non-null  float64
 10  net              16792 non-null  str    
 11  id               16792 non-null  str    
 12  updated          16792 non-null  str    
 13  place            16792 non-null  str    
 14  type             16792 non-null  str    
 15  horizontalError  6609 non-null   float64
 16  depthError       12366 non-null  float64
 17  magError         7173 non-null   float64
 18  magNst           13935 non-null  float64
 19  status           16792 non-null  str    
 20  locationSource   16792 non-null  str    
 21  magSource        16792 non-null  str    
dtypes: float64(12), str(10)
'''

'''
Before you trust a number, check the size, the types, the holes and the range.
Do universal cleansing before pass onto individual members

Plan:
1. Remove non earthquake events, such as nuclear explosion - we are only interested
in earthquakes.
2. Remove columns that are not need for analysis - less columns would be less daunting
3. Change the time from UTC to JST - so we are matching the japanese time
4. Check duplicates - to avoid repeated data in analysis
5. Cleanse the place column - separate the column, so can extract the country,
then to filter for earthquake only happened in Japan for our analysis.
6. Depth error - may try to fix the error in data
7. Mag error - may try to fix the error in data
8. Horizontal error - may try to fix the error in data
'''

### 1. Remove non earthquake events ###
# Used AI to generate code
# Find and inspect the non earthquake events
df[df['type'] != 'earthquake']['type'] #5 nuclear explosions
df = df[df['type'] == 'earthquake']
df.shape #(16787, 22) reduced from 16792 to 16787

### 2. Remove columns that are not need for analysis ###
# Used AI to generate code
# Columns such as status,locationSource,magSource,type, net can be removed
# Can add back in if needed
df = df.drop(columns=['status','locationSource','magSource','type','net'])
df.shape #(16787, 17) columns reduced from 22 to 17

### 3. Change the time from UTC to JST ###
df['time'].head() # To check the current time format
'''
0    2000-01-03T18:01:26.370Z
1    2000-01-06T08:33:43.810Z
2    2000-01-09T04:02:23.680Z
3    2000-01-10T16:40:42.240Z
4    2000-01-11T23:43:56.450Z
Name: time, dtype: str
'''
# Use AI to convert UTC to JST
df['time'] = pd.to_datetime(df['time'], utc=True).dt.tz_convert('Asia/Tokyo')
'''
0   2000-01-04 03:01:26.370+09:00
1   2000-01-06 17:33:43.810+09:00
2   2000-01-09 13:02:23.680+09:00
3   2000-01-11 01:40:42.240+09:00
4   2000-01-12 08:43:56.450+09:00
Name: time, dtype: datetime64[us, Asia/Tokyo]
'''
# Spot check for time conversion, 2000-01-03T18:01:26.370Z is 2000-01-04 03:01:26.370+09:00 in JST, which is correct.
# Also checked using AI

# Also convert the updated column to JST
df['updated'].head()
'''
0    2014-11-07T01:09:16.899Z
1    2014-11-07T01:09:17.820Z
2    2025-12-19T22:47:25.149Z
3    2022-04-29T18:28:25.421Z
4    2022-04-29T18:28:26.719Z
Name: updated, dtype: str
'''
df['updated'] = pd.to_datetime(df['updated'], utc=True).dt.tz_convert('Asia/Tokyo')
'''
0   2014-11-07 10:09:16.899+09:00
1   2014-11-07 10:09:17.820+09:00
2   2025-12-20 07:47:25.149+09:00
3   2022-04-30 03:28:25.421+09:00
4   2022-04-30 03:28:26.719+09:00
Name: updated, dtype: datetime64[us, Asia/Tokyo]
'''

### 4. Check duplicated rows ###
# Used AI for duplication checks
df.duplicated().sum() #0 duplicates
# Check duplicated id
df['id'].duplicated().sum() #0 duplicates
# Therefore no duplicates found

### 5. Cleanse the place column ###
# Split the place columns into km, location, and country
# Use km as the first separator, comma as the scond separator
# If there is no km, km column will be NaN, if there is no country, country column will be NaN
# Used AI to search for appropriate regex to split the place column into km, location, and country
# AI used regex
place_parts = df['place'].str.extract(
    r'^(?:(?P<km>\d+(?:\.\d+)?) km )?(?P<location>[^,]+)(?:, (?P<country>.*))?$'
)
# Convert the km column to number
place_parts['km'] = pd.to_numeric(place_parts['km'])
df[['km', 'location', 'country']] = place_parts

# spot checked and found that the regex worked correctly, for example:
'''
>>> df.iloc[3][['km', 'location', 'country', 'place']]
km                                  NaN
location                  Bonin Islands
country                    Japan region
place       Bonin Islands, Japan region
'''
# Remove the original place column
df = df.drop(columns=['place'])

# Check where earthquakes occurred by country, and how many earthquakes occurred in each country
# Used AI to find the appropriate code to count the number of earthquakes by country
df['country'].value_counts()

# Filter the data to only include earthquakes in Japan
# Used AI, could be easier to filter the data to only include the word "Japan", but this works, don't want to use regex for simple filtering
# Regex can be used if this code is to be reused for future data cleansing, but for now, this works.
df = df[df['country'].isin(['Japan', 'Japan region', 'Japan Earthquake'])]
# Check data shape
df.shape #(15494, 19) reduced from (16787, 17)

# Remove the country column, since we only have earthquakes in Japan now
df = df.drop(columns=['country'])

### 6. Depth error ###
# First, unsure about the error whether is positive or negative
# And how big is the error
# Now let's work out the percentage of error
# Used AI for below codes
df['depth_error_pct'] = (df['depthError'] / df['depth'] * 100).round(0)
df['depth_error_pct'].describe()
'''
count    11442.000000
mean        32.812708
std        116.577763
min          0.000000
25%         10.000000
50%         18.000000
75%         24.000000
max       7671.000000
'''
# Check the number of error percentage that is above 10%
df['depth_error_pct'].gt(10).sum() #np.int64(8451)
# There are 8451 rows with errors greater 10%, let's check the proportion
df['depth_error_pct'].gt(10).sum()/len(df)
# np.float64(0.545436943332903), which is over 50% of the data has over 10% of depth error
# So we can't simply remove it

# Now what about 100% error percentage, because the 75th percentile is 24%.
df['depth_error_pct'].gt(100).sum()/len(df) #np.float64(0.040015489867045305)
# 4% of data has higher than 100% depth error
# so we could remove these
# add caveat so that we know the rest of depth data still consist errors

# Now remove remove the rows that have over 100% depth error 
df = df[df['depth_error_pct'].le(100) | df['depth_error_pct'].isna()]
len(df) #14874 rows

### 7. Magnitude error ###
# Now do the same to magnitude error
df['mag_error_pct'] = (df['magError'] / df['mag'] * 100).round(0)
df['mag_error_pct'].describe()

# As the error rate for magnitude is not too far off, I will remove the mag error percentage greater than 10%
df = df[df['mag_error_pct'].le(10) | df['mag_error_pct'].isna()]
len(df) #14868 rows

### 8. Horizontal error ###
'''
We also have horizontal errors, but given the time limitation we will caveat this
in our analysis.

The statistical uncertainty (± radius) of the epicenter calculation
meaning the true rupture location is estimated to be within 6.4 km of the reported latitude and longitude.
'''

#Output the cleansed data to a new csv file for further analysis
#df.to_csv("data/cleansed_data.csv", index=False)