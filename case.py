#escribe el código aquí
import pandas as pd
import numpy as np

def probar_hipotesis_espacial(ruta_csv):
    print("--- PASO 3: Cargar el conjunto de datos y seleccionar columnas ---")
    # Cargar el archivo CSV
    df = pd.read_csv(ruta_csv)
    
    # Seleccionar únicamente las columnas necesarias para probar la hipótesis
    df_subset = df[['Company Name', 'Datum', 'Status Mission', 'Status Rocket']].copy()
    print(f"Datos cargados. Filas totales: {len(df_subset)}")

    print("\n--- PASO 4: Limpieza de datos necesarios ---")
    # Eliminar posibles valores nulos en la fecha o estado de la misión
    df_subset = df_subset.dropna(subset=['Datum', 'Status Mission'])
    
    # Extraer el año de la columna de fecha (Datum) usando expresiones regulares
    df_subset['Year'] = df_subset['Datum'].str.extract(r'(\d{4})').astype(int)

    print("\n--- PASO 5: Generación de nuevas características ---")
    # Crear la característica 'Decade' para agrupar las misiones por décadas
    df_subset['Decade'] = (df_subset['Year'] // 10) * 10

    print("\n--- PASO 6: Prueba de la hipótesis (Estadísticas, filtrado y agrupamiento) ---")
    # Filtrar datos relevantes (por ejemplo, excluir registros incompletos si fuera necesario)
    # Agrupar por década y calcular la proporción de cada estado de misión
    tabla_exito_decada = df_subset.groupby('Decade')['Status Mission'].value_counts(normalize=True).unstack().fillna(0)
    
    # Convertir a porcentaje para una mejor lectura
    tabla_exito_porcentaje = tabla_exito_decada * 100

    print("\nPorcentaje de estados de misión por década:")
    print(tabla_exito_porcentaje.round(2))

    # Calcular estadísticas globales de éxito
    exito_total = (df_subset['Status Mission'] == 'Success').mean() * 100
    print(f"\nTasa de éxito global histórica: {exito_total:.2f}%")

    return tabla_exito_porcentaje

if __name__ == "__main__":
    # Ejecutar la función con el archivo de datos
    probar_hipotesis_espacial('Space_Corrected.csv')
