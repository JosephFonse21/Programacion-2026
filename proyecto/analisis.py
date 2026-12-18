"""
analisis.py:
Este archivo del proyecto se encarga de identificar dónde está el CSV y cómo se lee.
Y Los demás archivos le piden la tabla de los datos a este archivo. 

PASOS POR IMPLEMENTAR:


"""
#Las funciones paises_unicos y paises_cada_continente nos sirve como base para identificar de que paises y continentes son nuestros datos

def paises_unicos(datos): #Esta funcion especifica cuales son los paises de nuestros archivo y la cantidad de paises devuelta en una tupla.
   filtro_paises = datos["Country"].unique()
   filtro_paises = filtro_paises[filtro_paises != "Global"].tolist()
   return (filtro_paises,len(filtro_paises))

def paises_cada_continente(datos):
    filtro_continente = (datos["Continent"].value_counts()/50).astype("int")
    filtro_continente = filtro_continente.drop("Global")
    return filtro_continente

def top_canciones_populares(datos,top_cancion):
    top_canciones = (datos["Title"].value_counts()[:top_cancion])
    canciones_ordenadas = top_canciones.sort_values(ascending = False)
    return canciones_ordenadas

def top_canciones_pais(datos,pais, top_n):
    filtro = datos[datos["Country"]!= "Global"]
    datos_pais = filtro[filtro["Country"].astype(str).str.strip().str.lower() == pais.strip().lower()]
    if datos_pais.empty:
        return f"No se encontro el pais: '{pais}'"
    return (
        datos_pais.sort_values("Rank", ascending  = False)
        .head(top_n)[["Rank","Title","Artists","Album"]]
        .reset_index(drop=True)
    )
def top_artistas_pais(datos,pais):
    filtro =  (datos[datos["Country"]!= "Global"])
    datos_pais = filtro[filtro["Country"].astype(str).str.strip().str.lower() == pais.strip().lower()]
    if datos_pais.empty:
        return f"No se encontro el pais: '{pais}'"
    return(
        datos_pais.sort_values("Artists","Rank", ascending = False)
        .reset_index(drop=True)
    )

if __name__ == "__main__":
    from datos import preparar_datos
    datos = preparar_datos()
    if datos is not None:
        #print(f'{paises_unicos(datos)}\n')
       # print(paises_cada_continente(datos))
        #top_cancion = int(input("Escribe el numero top que quieres conocer: "))
        #print(top_canciones_populares(datos,top_cancion))
        pais = input("Escribe el pais en el que deseas conocer el artista top: ").strip()
        print(top_artistas_pais(datos,pais))
        #try:
            #top_n = int(input("Escribe el numero top que quieres conocer: "))
            #print(top_canciones_pais(datos, pais, top_n))
        #except ValueError:
            #print("Por favor, ingresa un número entero válido para el top.")