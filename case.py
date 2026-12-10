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



import matplotlib.pyplot as plt

# ==========================================
# CÓDIGO DE GRÁFICAS PARA LA PRESENTACIÓN
# ==========================================

# Recargar o reutilizar el DataFrame base y subconjunto
df_graficas = pd.read_csv('Space_Corrected.csv')
df_graficas['Year'] = df_graficas['Datum'].str.extract(r'(\d{4})').astype(int)
df_graficas['Decade'] = (df_graficas['Year'] // 10) * 10

# --- Gráfica 1: La tasa de éxito de las misiones espaciales aumentó significativamente tras las primeras décadas ---
tabla_exito_decada = df_graficas.groupby('Decade')['Status Mission'].value_counts(normalize=True).unstack().fillna(0) * 100

print("\n--- Números para Gráfica 1: Porcentaje de éxito por década ---")
print(tabla_exito_decada['Success'].round(2))

fig, ax = plt.subplots(figsize=(10, 6))
tabla_exito_decada['Success'].plot(kind='bar', color='royalblue', ax=ax)
ax.set_title('La tasa de éxito de las misiones espaciales supera el 90% desde la década de 1970', fontsize=12, fontweight='bold')
ax.set_xlabel('Década', fontsize=10)
ax.set_ylabel('Porcentaje de Éxito (%)', fontsize=10)
plt.xticks(rotation=0)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.savefig('grafica1.png', dpi=150, bbox_inches='tight')
plt.close()


# --- Gráfica 2: Las empresas con mayor volumen de lanzamientos espaciales ---
top_empresas = df_graficas['Company Name'].value_counts().head(10)

print("\n--- Números para Gráfica 2: Top 10 empresas por número de lanzamientos ---")
print(top_empresas)

fig, ax = plt.subplots(figsize=(10, 6))
top_empresas.sort_values().plot(kind='barh', color='darkorange', ax=ax)
ax.set_title('CASC y RVSN USSR lideran el volumen histórico de lanzamientos espaciales', fontsize=12, fontweight='bold')
ax.set_xlabel('Número de Lanzamientos', fontsize=10)
ax.set_ylabel('Empresa / Agencia', fontsize=10)
plt.grid(axis='x', linestyle='--', alpha=0.7)
plt.savefig('grafica2.png', dpi=150, bbox_inches='tight')
plt.close()


# --- Gráfica 3: Estado actual de los cohetes utilizados ---
estado_cohetes = df_graficas['Status Rocket'].value_counts()

print("\n--- Números para Gráfica 3: Estado de los cohetes ---")
print(estado_cohetes)

fig, ax = plt.subplots(figsize=(8, 6))
estado_cohetes.plot(kind='pie', autopct='%1.1f%%', colors=['forestgreen', 'firebrick'], startangle=90, ax=ax, ylabel='')
ax.set_title('La gran mayoría de los cohetes históricos se encuentran retirados', fontsize=12, fontweight='bold')
plt.savefig('grafica3.png', dpi=150, bbox_inches='tight')
plt.close()

print("\n¡Las 3 gráficas han sido generadas y guardadas exitosamente como PNG!")

