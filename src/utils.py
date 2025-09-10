def calculate_total_hours(entry_time, exit_time):
    if entry_time and exit_time:
        total_hours = (exit_time - entry_time).total_seconds() / 3600
        return round(total_hours, 2)
    return 0

def format_date(date):
    return date.strftime("%Y-%m-%d %H:%M:%S")

def get_monthly_total_hours(records):
    monthly_hours = {}
    for record in records:
        month = record['date'].strftime("%Y-%m")
        if month not in monthly_hours:
            monthly_hours[month] = 0
        monthly_hours[month] += calculate_total_hours(record['entry_time'], record['exit_time'])
    return monthly_hours