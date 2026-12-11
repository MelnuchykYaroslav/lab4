from datetime import datetime, timedelta
def use_datetime():
    now = datetime.now()
    return f'Datetime: Зараз: {now.strftime("%Y-%m-%d %H:%M")}, Через тиждень: {(now + timedelta(days=7)).strftime("%Y-%m-%d")}'