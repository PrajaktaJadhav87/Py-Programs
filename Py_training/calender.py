# Display Calendar
import calendar

def display_calendar():
    year = int(input("Enter year: "))
    month = int(input("Enter month (1-12): "))
    print()
    print(calendar.month(year, month))

display_calendar()