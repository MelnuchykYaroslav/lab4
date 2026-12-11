import pandas as pd
def use_pandas():
    scores = [95, 88]
    data = {"Студент": ["Олексій", "Марія"], "Бал": scores}
    return f'Pandas: Створено DataFrame:\n{pd.DataFrame(data).to_string(index=False)}'