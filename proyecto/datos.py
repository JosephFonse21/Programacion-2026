"""
datos.py:
Este archivo del proyecto se encarga de identificar dónde está el CSV y cómo se lee.
Y Los demás archivos le piden la tabla de los datos a este archivo. 

PASOS POR IMPLEMENTAR:

  1. Se va a Importar pandas con el alias pd, y Path desde la biblioteca pathlib.

  2. Se va a crear la constante RUTA: la carpeta donde está ESTE archivo (use __file__ y .parent)
     unida con el nombre "SpotifyTopSongsByCountry - May 2020.csv".

  3. Función cargar_datos(ruta)
       -Se encarga de intentar leer el CSV que está en ruta y devuelva la tabla con los datos del CSV.
       - Si el archivo por alguna razon no existe (FileNotFoundError), va a mostrar un mensaje claro
         y devuelva None.

  4. Función preparar_datos() 
       - Se va a hacer uso de la funcion cargar_datos con RUTA.
       - Si lo que obtuvo es None, entoces va a  devolver None.
       - Si no, devuelva la tabla con los datos del CSV
     Esta es la función que usarán analisis.py, graficos.py y app.py para conseguir acceso a los datos.
"""
from pathlib import Path

import pandas as pd

RUTA = Path(__file__).parent / "SpotifyTopSongsByCountry - May 2020.csv"

def cargar_datos(ruta):
     try:
          datos = pd.read_csv(ruta)
          return datos
     except FileNotFoundError:
          print(f"Error. No se encontró el archivo {ruta}")
          return None


def preparar_datos():
     datos = cargar_datos(RUTA)
     if datos is None:
          return None
     else:
          return datos

if __name__ == "__main__":
      print(preparar_datos().head())