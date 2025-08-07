
# Trabajo Práctico - Cazadores de Glorias:

Este proyecto fue desarrollado como trabajo práctico grupal para la materia **Informatica general (2024)**.

La consigna consiste en simular el rol de un periodista deportivo encargado de analizar el desempeño de países y atletas en los Juegos Olímpicos 2024. Para ello, se procesan datos provenientes de archivos `.csv` y `.txt`, y se generan reportes que permiten responder preguntas clave.

## Objetivos del proyecto

- Leer y procesar datos de atletas y medallas desde archivos externos.
- Filtrar países por continente y mostrar su desempeño en el medallero.
- Generar un ranking olímpico ordenado por cantidad de medallas (oro > plata > bronce).
- Buscar atletas que hayan ganado una cantidad específica de medallas y generar un archivo con esa información.

## Estructura del proyecto

📁 tp-cazadores-de-glorias
├── funciones.py # Módulo con todas las funciones lógicas
├── main.py # Script principal del programa
├── naciones_olimpicas.csv # Datos originales: continente, país, atleta
├── ganadores(1).txt # Datos originales: medallas por atleta
└── atletas_medallas.txt # Archivo generado con atletas que cumplen cierta condición

## Archivos de entrada

- `naciones_olimpicas.csv`: contiene tres columnas (Continente, País, Atleta).
- `ganadores(1).txt`: contiene bloques de datos con Nombre del Atleta, País y Medallas (Oro, Plata, Bronce), separados por "---".

## Archivo de salida

- `atletas_medallas.txt`: se genera automáticamente si se encuentran atletas con la cantidad exacta de medallas ingresada por el usuario.

## Funcionalidades principales

El programa se ejecuta desde `main.py` e incluye:

1. **Lectura y validación de archivos**
   - Se cargan correctamente los datos desde archivos `.csv` y `.txt`.

2. **Filtrado por continente**
   - Permite al usuario ingresar un continente y devuelve los países participantes.

3. **Mostrar medallas por país**
   - Calcula el total de medallas obtenidas por cada país de un continente seleccionado.

4. **Ranking olímpico**
   - Ordena los países según la cantidad de medallas de oro, luego plata, luego bronce.

5. **Búsqueda de atletas por cantidad de medallas**
   - Solicita al usuario un número entero.
   - Genera un archivo de texto con los atletas que tienen exactamente esa cantidad de medallas.

## Tecnologías utilizadas

- Python 3
- Módulo `csv` para lectura de archivos
- Funciones definidas por el usuario
- Validación de entradas (`try` / `except`)
- Manipulación de listas, strings y archivos


Trabajo grupal realizado por estudiantes de la materia.

## Notas adicionales

Este proyecto refleja conocimientos de programación adquiridos durante el primer cuatrimestre de la carrera. Fue subido posteriormente como parte de la construcción de un portfolio académico y profesional.