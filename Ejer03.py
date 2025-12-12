import matplotlib.pyplot as plt

temperaturas = [12, 13, 11, 15, 16, 14, 10]

plt.plot(temperaturas, marker="o")
plt.title("Temperaturas semanales")
plt.xlabel("Dia")
plt.ylabel("Temperatura (°C)")
plt.grid()
plt.show()