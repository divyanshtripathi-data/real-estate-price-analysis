# Real Estate Price Analysis (Python EDA)

Exploratory data analysis of property listings using Pandas, Seaborn and Matplotlib.

![Area vs rate per sqft](area_vs_rate.png)

## Data cleaning
- Standardised column names and text values
- Converted price, area and rate per sqft to numbers
- Fixed misspelled company names
- Removed duplicates and unrealistic BHK values (above 10)

## Key findings
- The costliest listing is a 6 BHK in DLF Camellias, Sector 42 (about 122.6 crore).
- Baliawas has the highest average price; Sector 42 has the highest average rate per sqft.
- Ready-to-move listings average slightly more than under-construction ones.
- RERA-approved listings do not show a price premium.
- Villas have the highest average rate per sqft.

These are simple averages, so localities or categories with few listings can skew them.

## How to run
    pip install pandas matplotlib seaborn
    python main.py
