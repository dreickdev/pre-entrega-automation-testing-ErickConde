import csv
import json
from pathlib import Path

def leer_csv_login(nombre_archivo):
    """
    Lee el archivo CSV y devuelve una lista de tuplas.
    Convierte el string 'True'/'False' a booleano real.
    """
    ruta_archivo = Path("datos") / nombre_archivo
    casos = []
    
    with open(ruta_archivo, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
           
            debe_funcionar = row['debe_funcionar'] == 'True'
            casos.append((row['usuario'], row['clave'], debe_funcionar))
            
    return casos

def leer_json_productos(nombre_archivo):
    """
    Lee el archivo JSON y devuelve una lista de nombres de productos.
    """
    ruta_archivo = Path("datos") / nombre_archivo
    
    with open(ruta_archivo, 'r', encoding='utf-8') as jsonfile:
        data = json.load(jsonfile)
        
        return data