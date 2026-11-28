import os
import re
import glob
import time
import pandas as pd

# ==========================================
# CONFIGURACIÓN Y PARÁMETROS
# ==========================================

# Directorio que contiene las subcarpetas con los CSVs por año
CARPETA_CSV = os.getenv("CARPETA_CSV", "csv")

# Archivo de salida consolidado en la raíz del proyecto
ARCHIVO_SALIDA = os.getenv("ARCHIVO_SALIDA", "COVID19MEXICO_CONSOLIDADO.csv")

# Tamaño de bloque (chunks) para no saturar la memoria RAM
CHUNK_SIZE = 200_000

# Filtro por entidad: "01" corresponde a Aguascalientes.
_entidad_env = os.getenv("ENTIDAD_FILTRO", "01")
ENTIDAD_FILTRO = None if _entidad_env in ("", "None", "NONE", "null") else _entidad_env

# Reducción de la clasificación final de COVID de 7 variantes a 2
mapa_clasificacion = {
    1: "Positivo",
    2: "Positivo",
    3: "Positivo",
    4: "Negativo",
    5: "Negativo",
    6: "Positivo",
    7: "Negativo",
}

# Columnas que no se van a utilizar y deben ser eliminadas
quitar = {
    "ID_REGISTRO",
    "NEUMONIA",
    "EMBARAZO",
    "INDIGENA",
    "PAIS_ORIGEN",
    "PAIS_NACIONALIDAD",
    "MIGRANTE",
    "OTRA_COM",
    "HABLA_LENGUA_INDIG",
    # Columnas añadidas a partir de 2024 para influenza/coinfección no presentes en 2020-2023
    "CLASIFICACION_FINAL_FLU",
    "RESULTADO_PCR_COINFECCION",
}

# Homogeneización de nombres de columnas (a partir de 2024 cambiaron algunos nombres oficiales)
renombrar_columnas = {
    "CLASIFICACION_FINAL_COVID": "CLASIFICACION_FINAL",
    "RESULTADO_PCR": "RESULTADO_LAB",
}

# ==========================================
# BÚSQUEDA Y ORDENAMIENTO DE ARCHIVOS
# ==========================================

def obtener_archivos_csv(ruta_base):
    """Busca recursivamente todos los archivos CSV y los ordena por año."""
    patron = os.path.join(ruta_base, "**", "*.csv")
    archivos = glob.glob(patron, recursive=True)
    
    # Excluir posibles archivos generados previamente
    archivos = [f for f in archivos if ARCHIVO_SALIDA not in os.path.basename(f)]
    
    def extraer_anio(ruta):
        match = re.search(r"202\d", ruta)
        return int(match.group(0)) if match else 9999
        
    archivos.sort(key=extraer_anio)
    return archivos

# ==========================================
# PROCESAMIENTO Y LIMPIEZA
# ==========================================

def procesar_csvs():
    archivos = obtener_archivos_csv(CARPETA_CSV)
    if not archivos:
        print(f"No se encontraron archivos CSV dentro de '{CARPETA_CSV}'.")
        return

    print("=" * 60)
    print("INICIANDO CONSOLIDACIÓN Y LIMPIEZA DE DATASETS")
    print("=" * 60)
    print(f"Archivos encontrados ({len(archivos)}):")
    for f in archivos:
        print(f" - {f}")
    print(f"Filtro de entidad: {'Todos los estados' if ENTIDAD_FILTRO is None else f'Entidad {ENTIDAD_FILTRO}'}")
    print(f"Archivo de salida: {ARCHIVO_SALIDA}")
    print("=" * 60)

    # Si ya existía un archivo previo de salida, lo eliminamos para comenzar limpio
    if os.path.exists(ARCHIVO_SALIDA):
        os.remove(ARCHIVO_SALIDA)

    tiempo_inicio = time.time()
    total_filas = 0
    total_positivos = 0
    total_negativos = 0
    es_primer_bloque = True
    columnas_orden = None

    for idx, archivo in enumerate(archivos, start=1):
        nombre_archivo = os.path.basename(archivo)
        carpeta_padre = os.path.basename(os.path.dirname(archivo))
        print(f"\n[{idx}/{len(archivos)}] Procesando: {carpeta_padre}/{nombre_archivo}...")

        filas_archivo = 0
        tiempo_archivo = time.time()

        # Lectura por bloques (chunks) para optimizar memoria RAM
        lector = pd.read_csv(
            archivo,
            chunksize=CHUNK_SIZE,
            dtype={"ENTIDAD_UM": str, "ENTIDAD_NAC": str, "ENTIDAD_RES": str, "MUNICIPIO_RES": str},
            low_memory=False,
            encoding="utf-8"
        )

        for chunk in lector:
            # 1. Homogeneizar nombres de columnas si aplican (2024+)
            chunk = chunk.rename(columns=renombrar_columnas)

            # 2. Filtrar entidad si se definió (ej. solo Aguascalientes '01')
            if ENTIDAD_FILTRO is not None:
                chunk = chunk.query(f"ENTIDAD_UM == '{ENTIDAD_FILTRO}'").copy()
                if chunk.empty:
                    continue

            # 3. Eliminar columnas que están en 'quitar'
            cols_a_eliminar = [c for c in quitar if c in chunk.columns]
            if cols_a_eliminar:
                chunk = chunk.drop(columns=cols_a_eliminar)

            # 4. Reducir la clasificación final a solo 2 variantes (Positivo / Negativo)
            if "CLASIFICACION_FINAL" in chunk.columns:
                chunk["ESTATUS"] = chunk["CLASIFICACION_FINAL"].map(mapa_clasificacion)
                # Conteo de estatus
                conteo = chunk["ESTATUS"].value_counts()
                total_positivos += int(conteo.get("Positivo", 0))
                total_negativos += int(conteo.get("Negativo", 0))

            # 5. Garantizar orden idéntico de columnas para todos los bloques
            if es_primer_bloque:
                columnas_orden = list(chunk.columns)
            else:
                chunk = chunk[columnas_orden]

            # 6. Escribir al archivo consolidado
            chunk.to_csv(
                ARCHIVO_SALIDA,
                mode="a",
                index=False,
                header=es_primer_bloque,
                encoding="utf-8"
            )

            filas_archivo += len(chunk)
            total_filas += len(chunk)
            es_primer_bloque = False

        duracion_archivo = time.time() - tiempo_archivo
        print(f" -> Filas procesadas de este archivo: {filas_archivo:,} ({duracion_archivo:.1f} s)")

    duracion_total = time.time() - tiempo_inicio
    tamano_gb = os.path.getsize(ARCHIVO_SALIDA) / (1024 ** 3) if os.path.exists(ARCHIVO_SALIDA) else 0

    print("\n" + "=" * 60)
    print("PROCESO TERMINADO CON ÉXITO")
    print("=" * 60)
    print(f"Total general de registros consolidados: {total_filas:,}")
    print(f"Total casos Positivos : {total_positivos:,}")
    print(f"Total casos Negativos : {total_negativos:,}")
    print(f"Tiempo total          : {duracion_total:.1f} segundos ({duracion_total/60:.2f} minutos)")
    print(f"Tamaño del archivo    : {tamano_gb:.2f} GB ({ARCHIVO_SALIDA})")
    print("=" * 60)

    # Muestra de resumen rápido del dataset consolidado
    print("\nPrimeras 5 filas del archivo consolidado:")
    muestra = pd.read_csv(ARCHIVO_SALIDA, nrows=5)
    print(muestra[["FECHA_ACTUALIZACION", "ENTIDAD_UM", "EDAD", "CLASIFICACION_FINAL", "ESTATUS"]])


if __name__ == "__main__":
    procesar_csvs()