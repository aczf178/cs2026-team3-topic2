# AI Usage (Xiaomin)

## Tool

- **Chatbot/agent:** Copilot Fusion
- **Version:** Standard
- **Tasks:** Python data cleaning, UTC-to-JST conversion, data filtering, regex splitting, chart creation, and trend analysis
- **Al was wrong:** In the magnitude script, the prompt “remove the log from the magnitude column” produced `10 ** df["mag"]`. This creates $10^{mag}$ values rather than meaningfully removing a logarithmic scale.
- **How I found it:** The `describe()` output showed a maximum `delog_mag` value of approximately $1.26 \times 10^9$, while the original magnitude maximum was only 9.1.
- **What I checked ourselves:** I inspected the scatter chart, checked the percentile statistics, tested the JST conversions against known UTC values, spot-checked the regex output, and verified the cleaning output shapes.

## Real Prompts Used

- “Plot a earthquake heatmap using the dataset and also show the japan region.”
- “Create code for a facet scatter plot, for nst vs rms, dmin vs rms, gap vs rms vertically one by one. Also show the trend lines for median and mean.”
- “remove the log from the magnitude column in df”
- “generate python code to plot a scatter chart for df["mag"] vs df["rms"]”
- “generate python code to plot a scatter chart for df["mag"] vs df["rms"]. Also include the mean and median trend lines on chart.”
- “generate python to plot a barchart of average rms group by magType”
- “Use km as the first separator, comma as the second separator to split the place column into km, location, and country.”

## AI-Generated Work

The AI-assisted code supported:

- Filtering the dataset to earthquake events
- Removing unused columns
- Converting timestamps from UTC to Japan Standard Time
- Checking duplicate rows and IDs
- Splitting the `place` column into distance, location, and country fields
- Filtering the dataset to Japan
- Calculating depth and magnitude error percentages
- Creating the geographic heatmap
- Creating magnitude, location, station-count, and magnitude-method charts
- Adding mean and median trend lines

## Mistake and Correction

The AI-generated expression `10 ** df["mag"]` was intended to remove the magnitude logarithmic scale. However, this is not an appropriate conversion and produced an extreme outlier at $1.26 \times 10^9$.

I found the issue by:

1. Plotting magnitude against RMS
2. Running `df[['mag','delog_mag', 'rms']].describe()`
3. Comparing the original magnitude range with the transformed values
4. Identifying that the true magnitude value 9.1 was the source of the extreme transformed value

I then retained the original `mag` values for the main analysis and treated the generated `delog_mag` column only as a demonstration of the outlier.

## Independent Checks

I manually checked or verified:

- The five non-earthquake events were removed
- No duplicate rows or duplicate IDs remained
- UTC `2000-01-03T18:01:26.370Z` correctly became `2000-01-04 03:01:26.370+09:00` in JST
- The place-column regex correctly extracted values such as “Bonin Islands, Japan region”
- Earthquake records were filtered to Japan
- The final cleansed dataset contained 14,868 rows
- Magnitude and RMS outliers were identified using charts and descriptive statistics
- All charts, labels, and trend calculations were visually inspected
- Remaining horizontal, depth, and magnitude limitations were documented rather than silently ignored
# AI Usage Log (Midoli)

## Tool

- **Chatbot/agent:** ChatGPT
- **Version:** GPT-6
- **Tasks:** Generating code, understanding and using Git, and correcting English in slides

## One prompt

- “Make a Scatter Plot with LOESS Smoothing that compares the evolution of RMS depending to the depth.”

## AI was wrong

- When I asked for help merging my Git branch, the AI misunderstood and suggested a rebase instead.

## We checked

- We checked the definition of RMS.

# AI Usage Log (yuta-suzuki)

## Tools
- Claude Code (Claude Opus 5.5)

## Tasks
- **Code:** `distance_vs_rms_analysis.py`, `resample_data.py`, `correlation.py`
- **Cleaning:** Count samples in 10 km windows and downsample them to equal sizes
- **Charts:** Distance vs. RMS scatter plot, window counts, correlation with a fitted line
- **Text:** Explained `.sample()` and helped write this log

## One prompt
> windowサイズを10kmにして、サンプル数の偏りがあることをまずは数値で示してください。その後、すべてのwindowでサンプル数を揃えるため、resampleするべきだと思います。

(Use 10 km windows and first show the sample-size imbalance in numbers. Then resample so that every window has the same size.)

refer to draft_yuta-suzuki.txt

## AI was wrong
- The AI drew the fitted line out to 400 km, but the data only go up to 300 km. I saw the line run past the points in the plot and changed it to 0–300 km.
- The AI saved the column under a different name (`distance` instead of `km`) and patched it with a workaround. I found this by reading the code and changed it back to `km`.

## We checked
- I ran every script and compared the numbers with the figures.
- I checked the window counts: from 848 down to 59 before resampling, 50 in every window after.
- I compared r for the resampled data (0.008) with r for all data (0.040). Both show almost no correlation.
- I chose the settings myself: n = 50 and a 0–300 km range.


Xiaomin: to generate code for cleaning, analysis and charts, to understand the data and to correct english in slides

Yuta: to generate code, to explain parts I did not understand
