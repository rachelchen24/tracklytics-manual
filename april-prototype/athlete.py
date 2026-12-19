import numpy as np 
import pandas as pd
from scipy import stats
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt
import seaborn as sns
from race import Race

class Athlete():
    # Constructor
    def __init__(self, name: str, PB: float):
        self._name = name
        self._PB = PB
        self._past_races = None  # list of performances, type float
        self._current_races = None
        self._season_score = None
        self._year_score = None
        self._gutsiness_score = None
        self._total_score = None
        
    # Setters and Getters
    # Unable to change name. If you messed up just create a new athlete
    def name(self) -> str:
        return self._name

    def get_scores(self) -> list[float]:
        return [self._total_score, self._season_score, self._year_score, self._gutsiness_score]
        
    def get_PB(self) -> float:
        return self._PB

    def new_PB(self, newPB) -> None:
        self._PB = newPB
    
    def set_past_results(self, results: list['Race']) -> None:
        self._past_races = results
    
    def get_past_results(self) -> list['Race']:
        """
        Returns list of past results
        Should return None if doesn't exist. (I hope)
        """
        return self._past_races
    
    def set_curr_results(self, results: list[float]) -> None:
        self._current_races = results
        
    def get_curr_results(self) -> list[float]:
        """ 
        Returns list of past results
        Should return None if doesn't exist. (I hope)
        """
        return self._current_races
    
    def compute_season_trend(self) -> list[float]:
        race_floats = [r.time() for r in self._current_races]
        mean = np.mean(race_floats)
        sd = np.std(race_floats)
        # calculate mean, std, trend
        # need linear regression 
        x = np.linspace(1, len(race_floats), len(race_floats))  # independent is just 1, 2, 3, 4, 5
        y = race_floats  # races
        params = []
        params = np.polyfit(x, y, 1)
        return params

    def compute_year_trend(self) -> list[float]:
        # calculate win_rate, top3_rate, etc.
        race_floats = [r.time() for r in self._past_races]
        mean = np.mean(race_floats)
        sd = np.std(race_floats)
        # calculate mean, std, trend
        # need linear regression 
        x = np.linspace(1, len(race_floats), len(race_floats))  # independent is just 1, 2, 3, 4, 5
        y = race_floats  # races
        print(x, y)
        params = []
        params = np.polyfit(x, y, 1)
        return params

    def compute_gutsiness_score(self):
        pass  # championship performance vs regular meets

    def compute_total_score(self, w1, w2, w3):
        self.total_score = self._season_score*w1 + self._year_score*w2 + self._gutsiness_score*w3
        
    def __str__(self):
        return self._name + ': ' + str(self._PB) + ' 5k runner.'
    
        
