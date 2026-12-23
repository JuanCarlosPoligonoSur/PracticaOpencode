"""Lee notas.csv y muestra las medias por alumno, por módulo y del curso."""

import argparse
import csv
import sys
from pathlib import Path

ARCHIVO_NOTAS = Path(__file__).with_name("notas.csv")
COLUMNA_ALUMNO = "Alumno"


def formatear_numero(valor):
    """Devuelve un número con 2 decimales y coma decimal."""
    return f"{valor:.2f}".replace(".", ",")


def convertir_nota(texto):
    """Convierte una nota a float. Devuelve None si no es válida."""
    if texto is None:
        return None
    texto = texto.strip()
    if not texto:
        return None
    try:
        # Acepta tanto punto como coma decimal en el CSV.
        nota = float(texto.replace(",", "."))
    except ValueError:
        return None
    if not 0 <= nota <= 10:
        return None
    return nota


def cargar_datos(ruta):
    """Carga las filas válidas del CSV.

    Devuelve (alumnos, modulos, avisos), donde alumnos es una lista de
    (nombre, notas) y modulos la lista de nombres de asignaturas.
    """
    alumnos = []
    avisos = []

    with open(ruta, "r", encoding="utf-8-sig", newline="") as archivo:
        lector = csv.DictReader(archivo)
        if not lector.fieldnames:
            raise ValueError("El archivo CSV está vacío o no tiene cabecera.")

        cabecera = [campo.strip() for campo in lector.fieldnames if campo]
        if COLUMNA_ALUMNO not in cabecera:
            raise ValueError(
                f"Falta la columna '{COLUMNA_ALUMNO}' en la cabecera del CSV."
            )

        modulos = [campo for campo in cabecera if campo != COLUMNA_ALUMNO]
        if not modulos:
            raise ValueError("No se encontró ninguna asignatura en el CSV.")

        for numero_linea, fila in enumerate(lector, start=2):
            fila = {
                (clave.strip() if clave else clave): valor
                for clave, valor in fila.items()
                if clave is not None
            }

            if not any((valor or "").strip() for valor in fila.values()):
                continue  # Línea vacía

            nombre = (fila.get(COLUMNA_ALUMNO) or "").strip() or f"Línea {numero_linea}"
            notas = {}
            nota_invalida = False

            for modulo in modulos:
                texto_nota = fila.get(modulo)
                nota = convertir_nota(texto_nota)
                if nota is None:
                    avisos.append(
                        f"Aviso: fila omitida ({nombre}) — nota inválida en "
                        f"'{modulo}': {texto_nota!r}."
                    )
                    nota_invalida = True
                    break
                notas[modulo] = nota

            if nota_invalida:
                continue

            alumnos.append((nombre, notas))

    return alumnos, modulos, avisos


def media_alumno(notas):
    return sum(notas.values()) / len(notas)


def medias_por_modulo(alumnos, modulos):
    return {
        modulo: sum(notas[modulo] for _, notas in alumnos) / len(alumnos)
        for modulo in modulos
    }


def media_curso(alumnos, modulos):
    total = sum(notas[modulo] for _, notas in alumnos for modulo in modulos)
    n_notas = len(alumnos) * len(modulos)
    return total / n_notas


def alumnos_con_nota_baja(alumnos, umbral):
    """Devuelve los alumnos que tienen alguna nota por debajo de umbral."""
    return [
        (nombre, notas)
        for nombre, notas in alumnos
        if any(nota < umbral for nota in notas.values())
    ]


def mostrar_resultado(alumnos, modulos, avisos, umbral=None):
    for aviso in avisos:
        print(aviso)
    if avisos:
        print()

    if not alumnos:
        if umbral is not None:
            print(
                f"No hay alumnos con alguna nota por debajo de "
                f"{formatear_numero(umbral)}."
            )
        else:
            print("No hay alumnos con notas válidas para calcular medias.")
        return

    medias_alumnos = [
        (media_alumno(notas), nombre, notas) for nombre, notas in alumnos
    ]
    # Mayor media primero; en empate, orden alfabético por nombre.
    medias_alumnos.sort(key=lambda item: (-item[0], item[1].lower()))

    ancho = max(
        len("Media por alumno"),
        max(len(nombre) for _, nombre, _ in medias_alumnos),
    )
    ancho = max(ancho, 25)

    if umbral is None:
        print("Media por alumno (ordenada de mayor a menor)")
    else:
        print(
            "Alumnos con alguna nota por debajo de "
            f"{formatear_numero(umbral)} (ordenados de mayor a menor media)"
        )
    print("-" * ancho)
    for media, nombre, notas in medias_alumnos:
        linea = f"{nombre:<{ancho}} {formatear_numero(media):>6}"
        if umbral is not None:
            bajas = [
                f"{modulo}: {formatear_numero(nota)}"
                for modulo, nota in notas.items()
                if nota < umbral
            ]
            linea += f"  ({'; '.join(bajas)})"
        print(linea)

    print()
    print("Media por módulo")
    print("-" * ancho)
    for modulo, media in medias_por_modulo(alumnos, modulos).items():
        print(f"{modulo:<{ancho}} {formatear_numero(media):>6}")

    print()
    if umbral is None:
        etiqueta = "Media del curso"
    else:
        etiqueta = "Media de los alumnos mostrados"
    print(f"{etiqueta:<{ancho}} {formatear_numero(media_curso(alumnos, modulos)):>6}")


def analizar_argumentos():
    parser = argparse.ArgumentParser(
        description="Calcula las medias a partir de notas.csv."
    )
    parser.add_argument(
        "--suspensos",
        action="store_true",
        help=(
            "muestra solo los alumnos con alguna nota por debajo del umbral "
            "(por defecto 5)"
        ),
    )
    parser.add_argument(
        "--umbral",
        type=float,
        default=5.0,
        metavar="NOTA",
        help="nota límite para --suspensos (por defecto: 5)",
    )
    return parser.parse_args()


def main():
    args = analizar_argumentos()
    try:
        alumnos, modulos, avisos = cargar_datos(ARCHIVO_NOTAS)
    except FileNotFoundError:
        print(f"Error: no se encuentra el archivo {ARCHIVO_NOTAS.name}.")
        return 1
    except (ValueError, OSError, csv.Error) as error:
        print(f"Error al leer {ARCHIVO_NOTAS.name}: {error}")
        return 1

    umbral = args.umbral if args.suspensos else None
    if umbral is not None:
        if not 0 <= umbral <= 10:
            print("Error: --umbral debe estar entre 0 y 10.")
            return 1
        alumnos = alumnos_con_nota_baja(alumnos, umbral)

    mostrar_resultado(alumnos, modulos, avisos, umbral)
    return 0


if __name__ == "__main__":
    sys.exit(main())
