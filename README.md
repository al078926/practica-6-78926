# practica-6-78926
#Objetivo: Calcular los materiales necesarios y el costo total para construir un muro de ladrillos, basado en sus dimensiones (largo, alto, ancho/espesor).

Entrada de Datos: Pide al usuario que ingrese el largo, alto y ancho del muro en metros.
Validación: Verifica que los números ingresados sean positivos.
Cálculos Iniciales:
Calcula el área del muro (largo x alto).
Calcula el volumen del muro (área x ancho).
Cálculo de Materiales: Basado en el área del muro, usa tasas de consumo predeterminadas:
Ladrillos: Cantidad = Área * 60 piezas/m²
Mortero: Volumen de mortero = Área * 0.025 m³/m²
Cemento: A partir del volumen de mortero y una proporción (1:4), calcula el peso de cemento necesario y lo convierte a bolsas de 50 kg.
Arena: A partir del volumen de mortero y la misma proporción, calcula el volumen de arena necesario.
Cálculo de Costos: Multiplica la cantidad de cada material calculado por su precio unitario (definido al final del código).
Funciones Modulares:
validar_datos: Análisis (validación de entradas).
calcular_dimensiones, calcular_materiales_y_costos, mostrar_resultados: Diseño (cálculos y presentación).
pruebas: Pruebas (verifica que los cálculos principales funcionen con valores conocidos).
Matriz: Genera una matriz de 1s (simbólica) basada en el área del muro, cumpliendo parte del requisito de estructuras de datos.
Salida: Muestra en la consola las dimensiones, cantidad de materiales (ladrillos, cemento, arena), el volumen del muro y el costo total estimado.
