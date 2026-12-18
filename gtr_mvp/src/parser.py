import json
import pandas as pd
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent      # carpeta gtr_mvp
RUTA_CONFIG = BASE / "config" / "config.json"
RUTA_HTML = BASE / "data" / "raw" / "prueba.html"


def cargar_configuracion(ruta: Path = RUTA_CONFIG) -> dict:          # hueco 1
    if not ruta.is_file():
        raise FileNotFoundError(f"No encuentro el archivo {ruta}")
    with ruta.open(encoding="utf-8") as archivo:
        return json.load(archivo)


def leer_html(columnas_clave: list, ruta: Path = RUTA_HTML) -> pd.DataFrame:
    if not ruta.is_file():
        raise FileNotFoundError(f"No se encontró el HTML en: {ruta}")

    tablas = pd.read_html(ruta)        # si no hay tablas, lanza ValueError

    for tabla in tablas:
        # ¿TODAS las columnas clave están en esta tabla?
        if set(columnas_clave).issubset(tabla):                # hueco 2
            return tabla

    raise ValueError("Ninguna tabla tiene las columnas requeridas")


if __name__ == "__main__":
    config = cargar_configuracion()
    columnas = config["validacion"]["columnas_requeridas_html"]                     # hueco 3
    df = leer_html(columnas)
  