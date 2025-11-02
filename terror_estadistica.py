import math
import pandas as pd

# Datos de películas de terror históricas
peliculas = [
    "It (2017)", "The Sixth Sense (1999)", "It Chapter Two (2019)", 
    "The Exorcist (1973)", "Jaws (1975)", "The Conjuring (2013)", 
    "Get Out (2017)", "A Quiet Place (2018)", "The Ring (2002)", 
    "The Grudge (2004)", "Halloween (2018)", "The Conjuring 2 (2016)", 
    "Insidious: The Red Door (2023)", "The Nun (2018)", "Annabelle: Creation (2017)"
]

recaudaciones = [
    701.8, 672.8, 473.1, 441.3, 476.5, 319.5, 255.7, 340.9, 249.3, 196.2, 259.4, 320.4, 189.0, 365.6, 306.5
]

# Crear DataFrame
df = pd.DataFrame({
    'Pelicula': peliculas,
    'Recaudacion_Millones_USD': recaudaciones
})

print("="*20 + " DATOS ORIGINALES " + "="*20)
print(df)
print("\n" + "="*60 + "\n")

print("Análisis Estadístico Paso a Paso: Películas de Terror Históricas")


#1. MEDIA (PROMEDIO ARITMÉTICO)
'''¿En qué consiste?
La media es el valor promedio de un conjunto de datos. 
Representa el centro de gravedad de la distribución.
'''

def calcular_media(recaudaciones):
    media = sum(recaudaciones) / len(recaudaciones)
    return media

#2. MEDIANA
'''¿En qué consiste?
La mediana es el valor que divide la distribución en dos partes iguales. 
Es el valor central cuando los datos están ordenados.
'''

def calcular_mediana(recaudaciones):
    sorted_data = sorted(recaudaciones)
    n = len(recaudaciones)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_data[mid - 1] + sorted_data[mid]) / 2
    else:
        return sorted_data[mid]

#3. MODA
'''¿En qué consiste?
La moda es el valor que aparece con mayor frecuencia en un conjunto de datos.
'''

def calcular_moda(recaudaciones):
    frecuencia = {}
    for valor in recaudaciones:
        if valor in frecuencia:
            frecuencia[valor] += 1
        else:
            frecuencia[valor] = 1
    max_frecuencia = max(frecuencia.values())
    
    # Si todos los valores tienen frecuencia 1, no hay moda
    if max_frecuencia == 1:
        return None, max_frecuencia
    
    # Encontrar todos los valores que tienen la máxima frecuencia
    modas = [valor for valor, freq in frecuencia.items() if freq == max_frecuencia]
    
    return modas, max_frecuencia

#4. VARIANZA
'''¿En qué consiste?
La varianza muestral mide la dispersión promedio de los datos respecto a la media. 
Indica qué tan "esparcidos" están los datos.
'''

def calcular_varianza(recaudaciones):
    media = calcular_media(recaudaciones)
    suma_cuadrados = sum((x - media) ** 2 for x in recaudaciones)
    varianza = suma_cuadrados / (len(recaudaciones) - 1)
    return varianza


#5. DESVIACIÓN ESTÁNDAR
'''¿En qué consiste?
La desviación estándar es la raíz cuadrada de la varianza.  
Mide la dispersión típica de los datos respecto a la media, en las mismas unidades originales.
'''

def calcular_desviacion_estandar(varianza):
    return math.sqrt(varianza)


# Cálculos
media = calcular_media(recaudaciones)
mediana = calcular_mediana(recaudaciones)
moda, frecuencia_moda = calcular_moda(recaudaciones)
varianza = calcular_varianza(recaudaciones)
desviacion_estandar = calcular_desviacion_estandar(varianza)



# Resultados

print("="*60)
print("RESULTADOS ESTADÍSTICOS")
print("="*60)
print(f"Media: ${media:.2f} millones USD")
print(f"Mediana: ${mediana:.2f} millones USD")

if moda is None:
    print("Moda: No hay moda (todos los valores son únicos)")
else:
    print(f"Moda: ${moda[0]:.2f} millones USD (frecuencia: {frecuencia_moda})")

print(f"Varianza muestral: {varianza:.2f}")
print(f"Desviación estándar muestral: ${desviacion_estandar:.2f} millones USD")
