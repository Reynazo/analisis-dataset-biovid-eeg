# Importamos las librerías necesarias
# pandas: manejo y análisis de datos
# matplotlib: creación de gráficos
# seaborn: gráficos estadísticos avanzados
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Cargar el dataset BioVid desde el archivo CSV
df = pd.read_csv("dataset_features_biovid.csv")

# Mostrar mensaje inicial
print("=== ANÁLISIS DE CORRELACIÓN Y EXPLICABILIDAD (XAI) ===")

# 2. Seleccionar solamente las columnas válidas
# IMPORTANTE:
# max_temp y mean_temp fueron eliminadas
# porque el ayudante indicó que contienen errores
columnas_interes = [

    # Variable que representa el nivel de dolor
    "class_id",

    # Señales biomédicas
    "ecg_bpm",               # Frecuencia cardíaca
    "gsr_peaks_count",       # Cantidad de picos de sudoración
    "gsr_max_amplitude",     # Intensidad máxima de sudoración

    # Actividad muscular facial
    "emg_trapezius_auc",
    "emg_corrugator_auc",
    "emg_zygomaticus_auc"
]

# 3. Limpiar los datos
# pd.to_numeric convierte valores a números
# errors="coerce" transforma errores en NaN
# dropna elimina filas vacías o inválidas
df_corr = (
    df[columnas_interes]
    .apply(pd.to_numeric, errors="coerce")
    .dropna()
)

# 4. Calcular matriz de correlación de Pearson
# Esto permite medir qué tan relacionadas están las variables
matriz_corr = df_corr.corr(method="pearson")

# 5. Mostrar matriz de correlación en consola
print("\nTABLA 1: Matriz de correlación:")
print(matriz_corr.round(2))

# 6. Guardar la matriz como archivo CSV
# Esto sirve para usar la tabla en el informe
matriz_corr.round(2).to_csv(
    "tabla_matriz_correlacion.csv"
)

# 7. Obtener variables más relacionadas con el dolor
# Se toma la columna class_id
# Se elimina class_id consigo misma
# Luego se ordena de mayor a menor
tabla_resumen = (
    matriz_corr["class_id"]
    .drop("class_id")
    .sort_values(ascending=False)
    .reset_index()
)

# 8. Cambiar nombres de columnas
tabla_resumen.columns = [
    "Variable",
    "Correlacion_con_Dolor"
]

# 9. Mostrar tabla resumen
print("\nTABLA 2: Variables más relacionadas con el dolor:")
print(tabla_resumen.round(3))

# 10. Guardar tabla resumen en CSV
tabla_resumen.round(3).to_csv(
    "tabla_resumen_correlacion_dolor.csv",
    index=False
)

# 11. Crear figura del heatmap
plt.figure(figsize=(10, 8))

# 12. Crear mapa de calor
# annot=True muestra números dentro del gráfico
# cmap="coolwarm" usa colores rojo y azul
# fmt=".2f" muestra 2 decimales
sns.heatmap(
    matriz_corr,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    vmin=-1,
    vmax=1,
    square=True
)

# 13. Agregar título al gráfico
plt.title(
    "Mapa de Calor - Señales Biomédicas y Dolor"
)

# 14. Ajustar automáticamente márgenes y textos
plt.tight_layout()

# 15. Guardar heatmap como imagen PNG
plt.savefig(
    "heatmap_correlacion_autonomica.png",
    dpi=300
)

# 16. Mostrar gráfico en pantalla
plt.show()

# 17. Mostrar archivos generados
print("\nArchivos generados:")
print("- tabla_matriz_correlacion.csv")
print("- tabla_resumen_correlacion_dolor.csv")
print("- heatmap_correlacion_autonomica.png")