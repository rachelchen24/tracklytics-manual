from datetime import date

class Race:
    def __init__(self, time: float, date: date, place: int):
        self._time = time
        self._date = date
        self._place = place
    
    ## Getters (Setters not necessary)
    def time(self) -> float:
        return self._time
        
    def getDate(self) -> date:
        return self._date
    
    def getPlace(self) -> int:
        return self._place
    
    def __str__(self) -> str:
        """ 
        toString method
        """
        return str(self._time)
    
    def __repr__(self):
        return str(self._time)