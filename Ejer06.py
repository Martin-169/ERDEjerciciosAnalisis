import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)
notas = np.random.randint(0, 11, 30)

plt.hist(notas, bins=range(12), edgecolor='black')
plt.title("Histograma de notas")
plt.xlabel("Nota")
plt.ylabel("Alumnos")
plt.xticks(range(0, 11))
plt.show()