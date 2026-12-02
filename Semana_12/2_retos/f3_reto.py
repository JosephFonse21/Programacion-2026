"""FILTRO 3 · RETO — Su propio año
Cargue el CSV en datos y cree:

  MI_ANIO              su año de nacimiento (número entre 1950 y 2024)
  desde_mi_anio        registros desde MI_ANIO en adelante (incluido)
  muchas_defunciones   registros con más de 25000 defunciones
  registro_MI_ANIO         el registro del año MI_ANIO 

Muestre cada tabla y su cantidad de filas.
RESULTADO ESPERADO: muchas_defunciones tiene 5 filas.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py r3
"""

# Escriba TODO su código debajo de esta línea

from pathlib import Path
import pandas as pd

DATOS = Path(__file__).parent / "nacimientos_defunciones.csv"
datos = pd.read_csv(DATOS)

filtro = datos["Año"] == 2001
mi_anio = datos.loc[filtro, "Año"].iloc[0]
print("Mi año de nacimiento\n",mi_anio)

filtro = datos["Año"] >= mi_anio
desde_mi_anio = datos[filtro]
print("Datos desde mi año:\n",desde_mi_anio,"\nCantidad de filas:",len(desde_mi_anio))

filtro = datos["Defunciones"] > 25000
muchas_defunciones = datos[filtro]
print("Registro de defunciones:\n",muchas_defunciones,"\nCantidad de defunciones:",len(muchas_defunciones))

filtro = datos["Año"] == 2001
registro_mi_anio = datos[filtro]
print("Registro mi año:\n", registro_mi_anio)