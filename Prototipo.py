import os
import hashlib

# ==========================================================
#  FUNCIÓN: hash_archivo
# ----------------------------------------------------------
#  Genera un hash SHA-256 del contenido de un archivo.
#  Esto permite identificar duplicados por contenido,
#  independientemente del nombre del archivo.
# ==========================================================
def hash_archivo(ruta_archivo, bloque=65536):
    sha = hashlib.sha256()

    # Abrimos el archivo en modo binario
    with open(ruta_archivo, 'rb') as f:
        while True:
            data = f.read(bloque)  # Leemos por bloques (evita problemas con archivos grandes)
            if not data:
                break
            sha.update(data)

    return sha.hexdigest()  # Devolvemos el hash final


# ==========================================================
#  FUNCIÓN: buscar_duplicados
# ----------------------------------------------------------
#  Recorre todos los archivos dentro de una carpeta
#  y sus subcarpetas. Calcula el hash del contenido
#  de cada archivo y detecta si otro archivo tiene
#  el mismo hash (es decir, mismo contenido).
# ==========================================================
def buscar_duplicados(carpeta):
    hashes = {}     # Diccionario que almacenará {hash: ruta_del_archivo}
    duplicados = [] # Lista donde se guardarán los archivos duplicados encontrados

    # Recorrer toda la estructura de carpetas
    for raiz, _, archivos in os.walk(carpeta):

        for archivo in archivos:
            ruta_completa = os.path.join(raiz, archivo)

            try:
                # Calculamos el hash del archivo
                hash_actual = hash_archivo(ruta_completa)

            except Exception as e:
                # En caso de error leyendo un archivo (permisos, corrupto, etc.)
                print(f"Error leyendo {ruta_completa}: {e}")
                continue

            # Si el hash ya existe, el archivo es duplicado
            if hash_actual in hashes:
                duplicados.append((ruta_completa, hashes[hash_actual]))

            else:
                # Si el hash no existe, lo guardamos como archivo único
                hashes[hash_actual] = ruta_completa

    return duplicados


# ==========================================================
#  BLOQUE PRINCIPAL DEL PROGRAMA
# ----------------------------------------------------------
#  Solicita al usuario la carpeta a analizar, ejecuta
#  la detección de duplicados y muestra los resultados.
# ==========================================================

if __name__ == "__main__":
    carpeta = input("Ingrese la ruta de la carpeta donde buscar duplicados: ")

    duplicados = buscar_duplicados(carpeta)

    if duplicados:
        print("\n========== ARCHIVOS DUPLICADOS ENCONTRADOS ==========\n")
        for dup, original in duplicados:
            print(f"DUPLICADO: {dup}")
            print(f"ORIGINAL : {original}\n")
    else:
        print("\nNo se encontraron archivos duplicados.")