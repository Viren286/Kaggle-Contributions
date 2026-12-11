# Kaggle Contributions: NIFTY 50 Daily Data (2007–2025)

A cleaned, date-sorted dataset of daily **NIFTY 50** index prices, plus the script that builds it.

## Files

| File | What it is |
| :--- | :--- |
| `NIFTY_DATA_SORTED.csv` | 4,486 trading days from 17-Sep-2007 to 30-Dec-2025 |
| `fullData.py` | Reads a raw NIFTY export, parses its dates, sorts by date and writes the sorted files |

### Columns in `NIFTY_DATA_SORTED.csv`

| Column | Meaning |
| :--- | :--- |
| `Date` | Trading day, `DD-Mon-YYYY` |
| `Open`, `High`, `Low`, `Close` | Index levels for the day |
| `Volume` | Volume as reported in the source (0 for many days) |
| `Year`, `Month`, `Day`, `DayOfWeek` | Calendar fields derived from `Date` |
| `Daily_Return` | % change in `Close` from the previous trading day (empty for the first row) |

## Regenerating it

```bash
pip install -r requirements.txt
python fullData.py NIFTY50_FULL_2000_2025.csv
```

The script tries several common date formats (falling back to auto-detection), sorts by date, removes exact duplicate rows, and writes:

- `NIFTY_DATA_SORTED.csv`
- `sorted_data.txt` (a human-readable table)

It then prints a summary with the date range and basic statistics.
