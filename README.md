# Cartelera de Cine
 
Programa de terminal hecho en Python para administrar la cartelera de un cine. Permite registrar películas, modificarlas, buscarlas, eliminarlas y ver un resumen con una tabla.
 
## Funciones del programa
 
| Opción | ¿Qué hace? |
|---|---|
| 1. Agregar nueva película | Registra una película con título, género, director y duración. El ID es asignado de manera automatica. |
| 2. Modificar datos | Cambia los datos de una película por su ID. Con Enter se deja el dato sin cambios. |
| 3. Buscar película | Muestra todos los datos de una película a partir de su ID. |
| 4. Eliminar película | Borra una película por su ID. |
| 5. Mostrar resumen | Muestra una tabla con todas las películas, la cantidad, el total de minutos y la duración promedio. |
| 6. Salir | Cierra el programa. |
  
 
## Ejemplo de uso
 
```
======Menu de Opciones======
1.Agregar nueva pelicula
2.Modificar datos
3.Buscar pelicula
4.Eliminar pelicula
5.Mostrar resumen
6.Salir
Elija una opcion: 1
 
Ingrese los datos requeridos
Titulo: Toy Story
Genero: Animacion
Director: John Lasseter
Duracion (minutos): 81
Pelicula Agregada: Toy Story - ID 1
```

 
## Cómo está organizado el código
 
Cada película es un **diccionario** y la cartelera es una **lista** de diccionarios:
 
```python
{"id": 1, "titulo": "Toy Story", "genero": "Animacion",
 "director": "John Lasseter", "duracion": 81}
```
 
Las funciones reciben datos y devuelven un resultado con el fin de que se pueda reutilizar el codigo a futuro fuera de la terminal:
 
| Función | ¿Qué devuelve? |
|---|---|
| agregar_pelicula() | La película que se agregó |
| buscar_pelicula() | La película encontrada, o `None` si el ID no existe |
| modificar_pelicula() | La película modificada, o `None` si el ID no existe |
| eliminar_pelicula() | La película eliminada, o `None` si el ID no existe |
| calcular_resumen() | Un diccionario con la cantidad, el total y el promedio |
 
 
## Validaciones
 
- El ID y la duración se revisan con `isdigit()`, así que solo se aceptan números enteros positivos.
- Si la cartelera está vacía, el programa avisa antes de buscar, modificar, eliminar o mostrar el resumen.
- Si el usuario escribe una opción inválida en el menú, se muestra un mensaje de error.
