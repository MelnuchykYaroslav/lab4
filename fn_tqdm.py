from tqdm import tqdm
import time
def use_tqdm():
    for _ in tqdm(range(5), desc='Прогрес'): time.sleep(0.01)
    return 'TQDM: Прогрес-бар успішно відпрацював'