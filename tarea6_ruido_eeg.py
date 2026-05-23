# Importamos las librerías necesarias
# pandas sirve para cargar y analizar tablas de datos
# numpy sirve para cálculos numéricos
import pandas as pd
import numpy as np

# 1. Cargar el archivo CSV del dataset EEG
df = pd.read_csv("dataset_features_eeg.csv")

print("=== REPORTE DE CALIDAD Y RUIDO - DATASET EEG ===")

# 2. Mostrar tamaño general del dataset
# df.shape entrega cantidad de filas y columnas
print(f"\n1. Total de registros en bruto (Filas, Columnas): {df.shape}")

# 3. Contar cuántas ventanas tiene cada paciente
# Cada paciente debería tener idealmente 80 ventanas
print("\n2. Auditoría de ventanas eliminadas por ruido extremo:")

conteo_epocas = df.groupby("subject_id").size()

# 4. Detectar pacientes con menos de 80 ventanas
# Estos pacientes perdieron ventanas durante el preprocesamiento
sujetos_incompletos = conteo_epocas[conteo_epocas < 80]

# 5. Mostrar resumen general
print(f"• Total de pacientes: {len(conteo_epocas)}")
print(f"• Pacientes a los que se les borró data por ruido: {len(sujetos_incompletos)}")

# 6. Mostrar detalle de pacientes incompletos
if len(sujetos_incompletos) > 0:

    print("\nPacientes afectados:\n")

    for sub_id, cant in sujetos_incompletos.items():

        # Calculamos cuántas ventanas se perdieron
        perdidas = 80 - cant

        # Calculamos el porcentaje de pérdida
        porcentaje = (perdidas / 80) * 100

        print(
            f"- Paciente {sub_id}: perdió {perdidas} ventanas "
            f"({cant}/80 recuperadas, {porcentaje:.1f}% perdido)"
        )

else:
    print("\n¡Excelente! Todos los pacientes tienen 80 ventanas.")

# 7. Detección de valores atípicos u outliers
print("\n3. Detección de ruido que se nos escapó (Outliers):")

# 8. Buscamos automáticamente las columnas EEG
# Se seleccionan columnas que contengan alpha, theta o beta
bandas = [
    col for col in df.columns
    if "alpha" in col or "theta" in col or "beta" in col
]

# 9. Lista donde se guardará el resumen de outliers
resumen_outliers = []

# 10. Revisamos cada banda EEG
for banda in bandas:

    # Calculamos la media de la banda
    media = df[banda].mean()

    # Calculamos la desviación estándar
    desviacion = df[banda].std()

    # Definimos el límite de outlier usando 3 desviaciones estándar
    limite = media + (3 * desviacion)

    # Filtramos los registros que superan ese límite
    outliers = df[df[banda] > limite]

    # Contamos cuántos outliers hay
    cantidad = len(outliers)

    # Guardamos los resultados en una lista
    resumen_outliers.append({
        "Banda": banda,
        "Outliers": cantidad,
        "Media": media,
        "Desviacion": desviacion,
        "Limite": limite
    })

    # Mostramos el resultado por cada banda
    print(
        f"- {banda}: {cantidad} registros "
        f"superaron el límite de {limite:.10f}"
    )

# 11. Convertimos el resumen en una tabla de pandas
tabla_outliers = pd.DataFrame(resumen_outliers)

# 12. Configuramos pandas para mostrar más decimales
pd.set_option("display.float_format", "{:.10f}".format)

# 13. Mostramos la tabla resumen en consola
print("\n4. Tabla resumen de outliers:")
print(tabla_outliers)

# 14. Guardamos la tabla como archivo CSV
tabla_outliers.to_csv("reporte_outliers_eeg.csv", index=False)

# 15. Mensaje final
print("\nReporte guardado como: reporte_outliers_eeg.csv")