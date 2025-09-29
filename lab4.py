import matplotlib.pyplot as plt
import numpy as np
import os

x = np.linspace(0, 10, 100)  
y = np.sin(x)              
plt.figure(figsize=(8, 5))
plt.plot(x, y, label="Seno", color="blue", linewidth=2)
plt.title("Gráfico de ejemplo con Matplotlib")
plt.xlabel("Eje X")
plt.ylabel("Eje Y")
plt.legend()
plt.grid(True)

# Guardar en la carpeta output
output_path = os.path.join("output", "grafico.png")
plt.savefig(output_path)

print(f"Gráfico guardado en: {output_path}")
