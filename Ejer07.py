import pandas as pd
import matplotlib.pyplot as plt

datos = {
    "Edad":  [18, 19, 20, 21, 22, 23, 24, 25],
    "Altura": [160, 162, 165, 168, 170, 172, 175, 178]
}

df = pd.DataFrame(datos)

plt.scatter(df["Edad"], df["Altura"])
plt.title("Relación entre edad y altura")
plt.xlabel("Edad")
plt.ylabel("Altura (cm)")
plt.grid()
plt.show()