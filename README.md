# Buscador de subdominios

Herramienta en Python que busca subdominios de un dominio a partir de una lista de palabras. No usa librerías externas. La he creado para entender cómo funciona el DNS y la fase de reconocimiento de un pentest.

## Qué hace

- Prueba cada palabra de la lista como subdominio y muestra los que existen con su IP.
- Usa 100 hilos para hacer varias consultas a la vez.
- Avisa si el dominio parece tener DNS comodín, porque los resultados podrían ser falsos.
- Muestra un mensaje claro si faltan argumentos o no se encuentra el archivo.

## Uso

```bash
python3 buscador.py <dominio> <archivo>
```

El archivo debe tener una palabra por línea. El repositorio incluye `palabras.txt`, una lista corta de prueba.

Ejemplo, con datos ilustrativos:

```text
$ python3 buscador.py ejemplo.com palabras.txt
www.ejemplo.com: 203.0.113.10
api.ejemplo.com: 203.0.113.25
```

Los resultados pueden salir en un orden distinto al de la lista, porque aparece primero el que contesta antes.

## Limitaciones

- Solo encuentra subdominios cuyo nombre esté en la lista.
- Solo consulta direcciones IPv4.
- Si hay DNS comodín, avisa, pero no filtra los resultados falsos.
- No distingue entre un subdominio que no existe y un fallo del DNS.

## Qué he aprendido

- Cómo se traduce un nombre a una IP mediante DNS.
- Qué es un DNS comodín y cómo detectarlo: si un nombre inventado devuelve una IP, los demás resultados no son fiables.
- A repartir consultas entre hilos para no esperar cada respuesta de una en una.

## Aviso legal

Proyecto educativo. Úsalo solo con dominios propios o con autorización expresa.
