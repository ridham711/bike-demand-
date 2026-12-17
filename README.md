# Bike-Sharing Demand Analysis & Forecasting
Predicting hourly bike rentals from time and weather data.

## Data
Bike Sharing Dataset, UCI Machine Learning Repository (ID 275), Capital Bikeshare, Washington D.C., 2011-2012. DOI: 10.24432/C5W894

## How to run
    pip install -r requirements.txt
    jupyter notebook notebooks/bike_analysis.ipynb
    streamlit run app.py

## Results
| Model | MAE | RMSE | R2 |
|---|---|---|---|
| Baseline | 94.8 | 138.5 | 0.59 |
| Linear regression | 97.3 | 132.3 | 0.63 |
| Random forest | 47.9 | 73.4 | 0.89 |

## Key findings
- Working days peak at commuter hours; weekends around midday.
- Light rain or snow cuts average demand by about 45%.
- Rides grew 64.9% from 2011 to 2012.

## Limitations
Old data, one city, no station-level data, 165 missing hours.
