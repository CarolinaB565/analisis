# analisis
analisis de datos de vuelos espaciales
# analisis de datos de vuelos espaciales

## Base de datos
Misiones espaciales históricas (fuente: Kaggle / Space_Corrected.csv). 4,324 filas y 9 columnas

## Hipótesis
"La tasa de éxito de las misiones espaciales ha evolucionado positivamente a lo largo de las décadas, superando el 90% de éxito en las épocas recientes en comparación con los inicios de la exploración espacial."

## Cómo la resolví
Seleccioné y limpié las columnas relevantes (Datum y Status Mission).
Extraje el año de la fecha y generé una nueva característica (Decade) para agrupar las misiones por décadas.
Agrupé por década y calculé el porcentaje de éxito utilizando groupby y proporciones normalizadas.
## Resultado
Se cumplió: la tasa de éxito pasó de un 31.37% en la década de 1950 a estabilizarse por encima del 90% de forma consistente desde la década de 1970 hasta la actualidad.
Hecho por Ana en Algorithmics.
