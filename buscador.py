import socket
import sys
from concurrent.futures import ThreadPoolExecutor

def hay_comodin(dominio):
    comodin = f"noexiste12345.{dominio}"

    try:
        ip = socket.gethostbyname(comodin)

        print("Aviso: este dominio tiene DNS comodín, los resultados pueden ser falsos")

    except socket.gaierror:
        pass

def probar_subdominio(dominio, palabra):

    palabra = palabra.strip()

    nombre = f"{palabra}.{dominio}"

    try:
        ip = socket.gethostbyname(nombre)

        print(f"{nombre}: {ip}")

    except socket.gaierror:
        pass

def buscador(archivo, dominio):

    with ThreadPoolExecutor(max_workers=100) as jefe:

        with open(archivo) as palabras:

            for palabra in palabras:

                jefe.submit(probar_subdominio, dominio, palabra)

def main():
    if len(sys.argv) != 3:
        sys.exit("Uso: python3 buscador.py <Dominio> <Archivo>")

    dominio = sys.argv[1]
    archivo = sys.argv[2]

    hay_comodin(dominio)

    try:
        buscador(archivo, dominio)
    except FileNotFoundError:
        sys.exit(f"Archivo {archivo} no encontrado")

main()
