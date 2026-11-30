from datetime import datetime  # Permite obtener la fecha y hora actual.


def escribir_log(ruta_log, nivel, detalle):
    # Formatea la fecha y hora actual del sistema.
    marca_tiempo = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    # Construye la línea que se guardará en el archivo de registro.
    linea = f"[{marca_tiempo}] [{nivel}] {detalle}\n"
    try:
        # Abre el archivo en modo agregar ("a") y lo cierra automáticamente al salir.
        with open(ruta_log, "a", encoding="utf-8") as archivo:
            # Escribe la línea del evento o error en el archivo.
            archivo.write(linea)
    except OSError as fallo_disco:
        # Si hay problema al escribir el archivo, informa en consola sin romper el programa.
        print(f"[AVISO LOG] No se pudo guardar el registro: {fallo_disco}")
