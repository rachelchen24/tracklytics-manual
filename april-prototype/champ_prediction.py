import numpy as np 
import pandas as pd
from scipy import stats
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt
import seaborn as sns

from athlete import Athlete
from race import Race
from datetime import datetime

def convert_seconds(time: str) -> float:
    """ 
    Helper method for create_race_file
    Converts a race time in format 12:43:08 to a float
    that is more easily comparable.
    """
    minutes, seconds = time.split(":")
    seconds_list = seconds.split(".")
    seconds = seconds_list[0]
    if len(seconds_list) > 1:
        tenths = seconds_list[1]
    else:
        tenths = 0
    return int(minutes) * 60 + int(seconds) + int(tenths) * 0.10

def parse_date(s: str):
    return datetime.strptime(s, "%m/%d/%Y").date()

def process_all_races(df) -> dict[str, list[Race]]:
    df = df.sort_values(["name", "race_date"])
    grouped = df.groupby("name")
    result = {}
    for name, group in grouped:
        races = []
        for _, row in group.iterrows():
            r = Race(
                time=convert_seconds(row["race_time"]),
                date=parse_date(row["race_date"]),
                place=row['place']
            )
            races.append(r)
        result[name] = races
    return result

def process_PBs(df) -> dict[str, float]:
    return {
        name: convert_seconds(pb)
        for name, pb in df.groupby("name")["PB"].first().items()
    }

def main():
    ## process file
    past_df = pd.read_csv('mens_5k_data2025.csv', sep=',', quotechar='"')
    past_df = past_df[["name", "PB", "race_date", "race_time", "place"]]
    
    #print(performance_list)
    
    performance_list = process_all_races(past_df)
    pb_list = process_PBs(past_df)

    # Create Grant object
    grant = Athlete('Grant Fisher', pb_list["Grant Fisher"])
    grant.set_past_results(performance_list["Grant Fisher"])
    athletes = []
    athletes.append(grant)
    """
    performance_mat = np.empty((2, len(athletes)))
    for i in range(len(athletes)):
        print('working')
        performance_mat[:][i] = athletes[i].compute_year_trend()
    print(performance_mat)
    performance_mat = performance_mat.T
    print(performance_mat)
    """
    print(grant.compute_year_trend())

    print(grant)
    print(grant.get_past_results())
main()