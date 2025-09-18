import datetime
# 09/02/2025 4:54 PM
def convert(date_time):
    format = '%m/%d/%Y -%H:%M:%S %p'
    datetime_str = datetime.datetime.strptime(date_time, format)

    return datetime_str