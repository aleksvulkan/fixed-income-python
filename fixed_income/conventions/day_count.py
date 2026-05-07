from datetime import date



class DayCountConvention:
    def year_fraction(self, start_date: date, end_date: date) -> float:
        raise NotImplementedError 
    
class Actual365(DayCountConvention):
    def year_fraction(self, start_date, end_date) -> float:
        return (end_date - start_date).days / 365

class Actual360(DayCountConvention):
    def year_fraction(self, start_date, end_date) -> float:
        return (end_date - start_date).days / 360

