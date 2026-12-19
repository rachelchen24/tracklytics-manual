# April prototype

The first version of Tracklytics: a men's 5K predictor I wrote by myself, without AI, from April 6 to 17, 2026, before the class project started. The files are unchanged from April 17.

- `athlete.py`: an athlete, their PB and their races, with a linear trend over a season
- `race.py`: one race (time, date, place)
- `champ_prediction.py`: reads the results and prints Grant Fisher's 2025 trend
- `mens_5k_data2025.csv`: 2025 men's 5K results

To run it (needs `numpy`, `pandas`, `scipy`, `scikit-learn`, `matplotlib` and `seaborn`):

```
cd april-prototype
python champ_prediction.py
```
