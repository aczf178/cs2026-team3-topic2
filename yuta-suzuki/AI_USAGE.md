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
