import pandas as pd
import matplotlib.pyplot as plt

productos = ["Cafe", "Té", "Sandwich", "Galleta", "Azucar"]
ventas = [120, 85, 45, 60, 95]

df = pd.DataFrame({"Producto": productos, "Ventas": ventas})

filtrat = df[df["Ventas"] > 80]

plt.bar(filtrat["Producto"], filtrat["Ventas"])
plt.title("Productos con ventas > 80")
plt.xlabel("Producto")
plt.ylabel("Ventas")
plt.show()