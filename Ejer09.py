import pandas as pd
import matplotlib.pyplot as plt

datos = {
    "Dia": ["Dl","Dl","Dt","Dt","Dc","Dc","Dj","Dj"],
    "Visitas": [120, 150, 130, 160, 140, 170, 110, 180]
}

df = pd.DataFrame(datos)

media = df.groupby("Dia")["Visitas"].mean()

print("Media de visitas por dia:")
print(media)

plt.bar(media.index, media.values)
plt.title("Media de visitas por dia")
plt.xlabel("Dia")
plt.ylabel("Visitas")
plt.show()