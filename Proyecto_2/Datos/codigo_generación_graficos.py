### Sesión 13
### Código para la generación de gráficos

## Carga de librerías
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

## Gráficos de barras: comparación entre categorías

# Definición de datos sintéticos
datos = pd.DataFrame({
    "Herramienta": [
        "Plataforma virtual",
        "Correo institucional",
        "Biblioteca digital",
        "Herramientas colaborativas",
        "Tutorías virtuales"
    ],
    "Porcentaje": [92, 87, 74, 68, 51]
}).sort_values("Porcentaje", ascending=True)

print (datos)

# Gráfico con pandas
datos.plot(
    x="Herramienta",
    y="Porcentaje",
    kind="barh",
    legend=False,
    title="Uso de herramientas digitales",
    xlabel="Estudiantes (%)",
    xlim=(0, 100),
    figsize=(7, 7)
)

# Gráfico con matplotlib
plt.figure(figsize=(7, 7))

plt.barh(
    datos["Herramienta"],
    datos["Porcentaje"]
)

plt.title("Uso de herramientas digitales")
plt.xlabel("Estudiantes (%)")
plt.xlim(0, 100)
plt.tight_layout()

## Histogramas y diagramas de caja: análisis de distribuciones

# Definición de datos sintéticos
np.random.seed(13)

datos = pd.concat([
    pd.DataFrame({
        "Programa": "Economía",
        "Puntaje": np.clip(np.random.normal(70, 10, 60).round(), 0, 100)
    }),
    pd.DataFrame({
        "Programa": "Ingeniería",
        "Puntaje": np.clip(np.random.normal(78, 8, 60).round(), 0, 100)
    }),
    pd.DataFrame({
        "Programa": "Ciencias Sociales",
        "Puntaje": np.clip(np.random.normal(65, 12, 60).round(), 0, 100)
    })
], ignore_index=True)

# Histograma con pandas
datos["Puntaje"].plot(
    kind="hist",
    bins=10,
    title="Distribución de puntajes",
    xlabel="Puntaje",
    ylabel="Número de estudiantes",
    xlim=(0, 100),
    figsize=(7, 7)
)

# Histograma con matplotlib
plt.figure(figsize=(7, 7))

plt.hist(datos["Puntaje"], bins=10, range=(0, 100))

plt.title("Distribución de puntajes")
plt.xlabel("Puntaje")
plt.ylabel("Número de estudiantes")
plt.xlim(0, 100)
plt.tight_layout()

# Diagrama de caja con pandas
grupos = ["Economía", "Ingeniería", "Ciencias Sociales"]

datos.pivot(
    columns="Programa",
    values="Puntaje"
)[grupos].plot(
    kind="box",
    title="Puntajes por programa",
    ylabel="Puntaje",
    ylim=(0, 100),
    figsize=(7, 7)
)

# Diagrama de caja con matplotlib
plt.figure(figsize=(7, 7))

valores = [
    datos.loc[datos["Programa"] == grupo, "Puntaje"]
    for grupo in grupos
]

plt.boxplot(valores, tick_labels=grupos)

plt.title("Puntajes por programa")
plt.ylabel("Puntaje")
plt.ylim(0, 100)
plt.tight_layout()

## Diagrama de dispersión: análisis de relaciones entre variables

# Definición de datos sintéticos
np.random.seed(25)

n = 100
horas = np.random.uniform(1, 10, n)
puntaje = 42 + 5.2 * horas + np.random.normal(0, 7, n)
puntaje = np.clip(puntaje, 0, 100)

datos = pd.DataFrame({
    "Horas_estudio": horas.round(1),
    "Puntaje": puntaje.round(1)
})

# Gráfico con pandas
datos.plot(
    x="Horas_estudio",
    y="Puntaje",
    kind="scatter",
    title="Tiempo de estudio y puntaje obtenido",
    xlabel="Horas de estudio por semana",
    ylabel="Puntaje",
    xlim=(0, 11),
    ylim=(0, 100),
    figsize=(7, 7),
    alpha=0.75
)

# Gráfico con matplotlib
plt.figure(figsize=(7, 7))

plt.scatter(
    datos["Horas_estudio"],
    datos["Puntaje"],
    alpha=0.75
)

plt.title("Tiempo de estudio y puntaje obtenido")
plt.xlabel("Horas de estudio por semana")
plt.ylabel("Puntaje")
plt.xlim(0, 11)
plt.ylim(0, 100)
plt.tight_layout()

## Gráfico de líneas: evolución temporal de la variable

# Definición de datos sintéticos
np.random.seed(42)

meses = pd.date_range("2024-01-01", periods=24, freq="MS")

tendencia = np.linspace(420, 650, 24)
estacionalidad = 25 * np.sin(2 * np.pi * np.arange(24) / 12)
ruido = np.random.normal(0, 12, 24)

usuarios = np.round(
    tendencia + estacionalidad + ruido
).astype(int)

datos = pd.DataFrame({
    "Mes": meses,
    "Usuarios_activos": usuarios
})

# Gráfico con pandas
datos.plot(
    x="Mes",
    y="Usuarios_activos",
    kind="line",
    marker="o",
    legend=False,
    title="Evolución mensual de usuarios activos",
    xlabel="Mes",
    ylabel="Usuarios activos",
    figsize=(7, 7)
)

# Gráfico con matplotlib
plt.figure(figsize=(7, 7))

plt.plot(
    datos["Mes"],
    datos["Usuarios_activos"],
    marker="o"
)

plt.title("Evolución mensual de usuarios activos")
plt.xlabel("Mes")
plt.ylabel("Usuarios activos")
plt.tight_layout()
