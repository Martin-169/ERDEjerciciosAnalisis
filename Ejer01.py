import pandas as pd

nombres = ["Anna", "Jordi", "Marta", "Pol", "Laia"]
notas = [7.5, 8.0, 6.0, 5.5, 9.0]

df = pd.DataFrame({
    "Nombres": nombres,
    "Nota": notas
})

print("Primeras 3 filas:")
print(df.head(3))

print("\nNota máxima:", df["Nota"].max())
print("Nota mínima:", df["Nota"].min())