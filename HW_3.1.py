"""
Create a function get_days_from_today(date_str)
 that calculates the number of days between 
 a given date and the current date.
 """

from datetime import datetime 

def get_days_from_today(date_str): 

    try:
        target_date = datetime.strptime(date_str, "%Y-%m-%d").date()
        today = datetime.today().date()
        delta = today - target_date
        return delta.days
    
    except ValueError:
        return "Incorrect date format. Expected 'YYYY-MM-DD'"
    
print(get_days_from_today("2025-09-28"))
print(get_days_from_today("1985-05-30"))