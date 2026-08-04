Problema 3: Se dispone de una matriz que contiene información de
inventario, con el siguiente formato:
[Código del artículo, Nombre del artículo, Stock actual, Stock mínimo
requerido]
Se requiere desarrollar una herramienta que determine qué artículos
necesitan ser reabastecidos.
Requisitos de desarrollo
•Matriz:
Crear una matriz con al menos 5 artículos.
•Módulos:
Implementar una función que determine la cantidad exacta a
pedir para cada artículo.
•Lógica de negocio:
o Si el stock actual es menor que el stock mínimo requerido,
la cantidad a pedir será:
-Stock mínimo requerido − Stock actual
-Si el stock actual es mayor o igual al stock mínimo, la
cantidad a pedir será cero.
•Salida:
Mostrar una lista con el nombre de cada artículo y la cantidad
exacta que debe ser solicitada.
