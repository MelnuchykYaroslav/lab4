import matplotlib.pyplot as plt
def use_matplotlib():
    plt.figure(figsize=(4, 2))
    plt.plot([1, 2, 3], [10, 20, 15], 'r-o')
    plt.title('Lab 4 Plot')
    plt.savefig('plot.png')
    plt.close()
    return "Matplotlib: Графік збережено як 'plot.png'"