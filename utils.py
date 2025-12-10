import datetime
import pytz

TZ = pytz.timezone('Europe/Moscow')

def get_current_time():
    return datetime.datetime.now(TZ)

def format_time(dt: datetime.datetime):
    return dt.strftime("%d.%m.%Y %H:%M:%S")

def format_duration(start: datetime.datetime, end: datetime.datetime = None):
    if not end:
        end = get_current_time()
    delta = end - start
    hours = delta.seconds // 3600
    minutes = (delta.seconds % 3600) // 60
    return f"{hours} ч {minutes} мин"

def format_date(dt: datetime.datetime):
    return dt.strftime("%d %B %Y")