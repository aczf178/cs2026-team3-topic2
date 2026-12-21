# AI Usage Log (yuta-suzuki)

AI tool: Claude Code. Question: "How difficult is it to predict the arrival of an earthquake?"

## `distance_vs_rms_analysis.py`
- **Request:** Extract `km` → `distance` and `rms` → `rms` from `cleansed_data.csv`, then scatter-plot them.
- **Result:** Many samples at short distances, few at long distances.

## `resample_data.py`
- **Request:** Show the sample-size imbalance numerically with 10 km windows, then resample to equalize it.
- **AI output:** Counted samples per window and downsampled each window without replacement (`random_state=42`).
- **Result:** 30 windows (0–300 km), from 848 samples (`[0, 10)`) down to 59 (`[290, 300)`), a 14.4× imbalance.
- **My decision:** Fixed 50 samples per window → 1,500 events.
- **Follow-up:** Asked how `.sample()` works. The AI explained it is simple random sampling (shuffle, then take the first n).

## `correlation.py`
- **Request:** Compute the correlation coefficient, plot a scatter with a red fitted line, and show r on the graph.
- **AI output:** `np.corrcoef`, a linear fit with `np.polyfit`, and a comparison with the non-resampled data.
- **Result:** r = 0.008 (resampled) and r = 0.040 (all data). Distance and RMS show almost no correlation.

## How I checked the output
- Ran every script and checked the numbers and figures myself.
- Asked the AI to explain parts I did not understand.
- Made my own choices (n = 50, line range 0–300 km).
