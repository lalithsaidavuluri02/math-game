import datetime
import pytz # Import pytz

print("My name is Lalith Sai Davuluri and I am 10 years old.")
print("DoB: 2nd Sep 2015")


amsterdam_timezone = pytz.timezone('Europe/Amsterdam')
current_time_amsterdam = datetime.datetime.now(amsterdam_timezone)
today = datetime.date.today()
tomorrow = today + datetime.timedelta(days=1)
yesterday = today - datetime.timedelta(days=1)

print(f"Yesterday's date is: {yesterday}")
print(f"Todays's date is: {today}")
print(f"Tomorrow's date is: {tomorrow}")