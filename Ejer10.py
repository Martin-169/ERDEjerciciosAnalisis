import pandas as pd
import matplotlib.pyplot as plt

df_example = pd.DataFrame({
    "Producto": ["Cafe", "Té", "Sandwich", "Galleta", "Azucar"],
    "Precio": [1.2, 1.0, 3.5, 0.8, 1.5],
    "Ventas": [120, 85, 45, 60, 95]
})

df_example.to_csv("ventas.csv", index=False)
print("Fichero ventas.csv creado.\n")

df = pd.read_csv("ventas.csv")
print("Datos cargados:\n", df, "\n")

print("Estadísticas generales:")
print(df.describe(include="all"), "\n")

plt.bar(df["Producto"], df["Ventas"])
plt.title("Ventas por producto")
plt.xlabel("Producto")
plt.ylabel("Ventas")
plt.show()

plt.scatter(df["Precio"], df["Ventas"])
plt.title("Relación entre Precio y Ventas")
plt.xlabel("Precio (€)")
plt.ylabel("Ventas")
plt.grid()
plt.show()

print("CONCLUSIONES:")
print("1. El producto más vendido és:", df.loc[df["Ventas"].idxmax(), "Producto"])
print("2. Hay una tendencia que los productos más caros venden menos (correlación negativa).")
print("3. Los productos economicos (Cafe, Azucar y Té) concentran la mayor parte de las ventas.")