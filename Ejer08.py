import pandas as pd
import matplotlib.pyplot as plt

anyos = [2020, 2021, 2022, 2023]
ventas = [40000, 42000, 39500, 45000]

df = pd.DataFrame({"Año": anyos, "Ventas": ventas})

plt.plot(df["Año"], df["Ventas"], marker="o")
plt.title("Evolución de las ventas anuales")
plt.xlabel("Año")
plt.ylabel("Ventas")
plt.grid()
plt.show()