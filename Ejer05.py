import matplotlib.pyplot as plt

categorias = ["Comer", "Transporte", "Ocio", "Otros"]
despensa = [300, 70, 120, 50]

plt.pie(despensa, labels=categorias, autopct="%1.1f%%")
plt.title("Distribución de la despensa mensual")
plt.show()