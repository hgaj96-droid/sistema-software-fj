from datetime import datetime


def escribir_log(ruta_log, nivel, detalle):
    marca_tiempo = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    linea = f"[{marca_tiempo}] [{nivel}] {detalle}\n"
    try:
        with open(ruta_log, "a", encoding="utf-8") as archivo:
            archivo.write(linea)
    except OSError as fallo_disco:
        print(f"[AVISO LOG] No se pudo guardar el registro: {fallo_disco}")