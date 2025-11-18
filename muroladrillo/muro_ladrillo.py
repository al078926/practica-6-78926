import math

def validar_datos(ancho_str, alto_str, largo_str): # Cambié "espesor" por "largo" para claridad

    try:
        ancho = float(ancho_str)
        alto = float(alto_str)
        largo = float(largo_str) 
        if ancho <= 0 or alto <= 0 or largo <= 0:
            return 
        return None
    except ValueError:
        return 

def calcular_dimensiones(ancho, alto, largo):
    
    area_muro = largo * alto 
    volumen_muro = area_muro * ancho 
    return area_muro, volumen_muro

def generar_matriz_simbolica(area):
    
    if area <= 0:
        return [[0]]
    lado = int(math.sqrt(area))
    if lado * lado < area:
        lado += 1 

    matriz = [[1 for _ in range(lado)] for _ in range(lado)]
    return matriz

def calcular_materiales_y_costos(area_muro, volumen_muro, precios):
   
    num_ladrillos = area_muro * 60.0

   
    volumen_mortero = area_muro * 0.025

    
    proporcion_cemento = 1 / (1 + 4) 
    densidad_cemento_aparente = 1400 
    rendimiento_mortero = 0.65 

    peso_cemento_kg = volumen_mortero * proporcion_cemento * densidad_cemento_aparente / rendimiento_mortero
    num_bolsas_cemento = peso_cemento_kg / 50.0

    proporcion_arena = 4 / (1 + 4) 
    volumen_arena_m3 = (volumen_mortero * proporcion_arena) / rendimiento_mortero

    resultados = []
    costo_total = 0.0

    precio_ladrillos = precios.get("Ladrillos (piezas)", 0.0)
    costo_ladrillos = num_ladrillos * precio_ladrillos
    costo_total += costo_ladrillos
    resultados.append({
        "material": "Ladrillos (piezas)",
        "cantidad": round(num_ladrillos, 2),
        "precio_unitario": precio_ladrillos,
        "costo": round(costo_ladrillos, 2)
    })

    precio_cemento_bolsa = precios.get("Cemento (bolsas)", 0.0) 
    costo_cemento = num_bolsas_cemento * precio_cemento_bolsa
    costo_total += costo_cemento
    resultados.append({
        "material": "Cemento (bolsas)", 
        "cantidad": round(num_bolsas_cemento, 2),
        "precio_unitario": precio_cemento_bolsa,
        "costo": round(costo_cemento, 2)
    })

    precio_arena_m3 = precios.get("Arena (m³)", 0.0)
    costo_arena = volumen_arena_m3 * precio_arena_m3
    costo_total += costo_arena
    resultados.append({
        "material": "Arena (m³)",
        "cantidad": round(volumen_arena_m3, 2),
        "precio_unitario": precio_arena_m3,
        "costo": round(costo_arena, 2)
    })

    resultados.append({
        "material": "Volumen de Muro (m³)",
        "cantidad": round(volumen_muro, 2),
        "precio_unitario": 0.0, 
        "costo": 0.0
    })

    return resultados, costo_total

def mostrar_resultados(ancho, alto, largo, area, volumen, materiales, costo_total, matriz):
  
    print("\n--- Resultados del Cálculo para el Muro ---")
    print(f"Dimensiones del muro: {largo} m de largo x {alto} m de alto x {ancho} m de ancho")
    print(f"Área del muro (frente): {area} m²")
    print(f"Volumen del muro: {volumen} m³")
    
    print(f"\nRepresentación simbólica del área del muro (Matriz de celdas):")
    for fila in matriz:
        print(fila)

    print("\nMateriales estimados y costos:")
    print("-" * 70)
    print(f"{'Material':<25} {'Cantidad':<15} {'Precio Unit.':<15} {'Costo':<12}")
    print("-" * 70)
    for item in materiales:
        if item['material'] == "Volumen de Muro (m³)": # No sumar al costo total
            print(f"{item['material']:<25} {item['cantidad']:<15.2f} {'-':<15} {'-':<12}")
        else:
            print(f"{item['material']:<25} {item['cantidad']:<15.2f} ${item['precio_unitario']:<14.2f} ${item['costo']:<11.2f}")
    print("-" * 70)
    print(f"\nCosto Total Estimado: ${costo_total:.2f} MXN")

def pruebas():
 
    print("Ejecutando pruebas básicas...")
    area_calc, vol_calc = calcular_dimensiones(0.15, 2.0, 5.0)
    area_esperada = 10.0 
    vol_esperado = 1.5  
    assert area_calc == area_esperada, f"Prueba de área fallida: Esperada {area_esperada}, Obtenida {area_calc}"
    assert vol_calc == vol_esperado, f"Prueba de volumen fallida: Esperado {vol_esperado}, Obtenido {vol_calc}"
    print("Prueba de cálculo de área y volumen: SI")

    precios_test = {
        "Ladrillos (piezas)": 8.0,  # 8 pesos por pieza
        "Cemento (bolsas)": 200.0,  # 200 pesos por bolsa de 50kg
        "Arena (m³)": 800.0         # 800 pesos por m³
    }
    resultados_test, costo_test = calcular_materiales_y_costos(area_esperada, vol_esperado, precios_test)

    # Verificar que el cálculo de ladrillos sea 600 piezas para 10 m² (10 * 60.0)
    ladrillos_esperados = 600.0
    ladrillos_obtenidos = next(item['cantidad'] for item in resultados_test if item['material'] == 'Ladrillos (piezas)')
    assert ladrillos_obtenidos == ladrillos_esperados, f"Prueba de cálculo de ladrillos fallida: Esperados {ladrillos_esperados}, Obtenidos {ladrillos_obtenidos}"
    print("Prueba de cálculo de ladrillos: SI")

    # Verificar volumen de mortero: 10 m² * 0.025 m³/m² = 0.25 m³
    # Proporción cemento: 1/5 * 0.25 / 0.65 = 0.0769 m³ cemento (aprox)
    # Peso cemento: 0.0769 m³ * 1400 kg/m³ / 0.65 =~ 164.6 kg
    # Bolsas: 164.6 kg / 50 kg/bolsa =~ 3.29 bolsas
    cemento_bolsas_esperadas = (0.25 * (1/5) * 1400 / 0.65) / 50
    cemento_bolsas_obtenidas = next(item['cantidad'] for item in resultados_test if item['material'] == 'Cemento (bolsas)')
    # Permitimos una pequeña diferencia por redondeo
    assert abs(cemento_bolsas_obtenidas - cemento_bolsas_esperadas) < 0.01, f"Prueba de cálculo de cemento fallida: Esperadas {cemento_bolsas_esperadas:.2f}, Obtenidas {cemento_bolsas_obtenidas:.2f}"
    print("Prueba de cálculo de cemento (bolsas): SI")

    # Verificar costo de ladrillos: 600 piezas * $8/pieza = $4800
    costo_ladrillos_esperado = 4800.0
    costo_ladrillos_obtenido = next(item['costo'] for item in resultados_test if item['material'] == 'Ladrillos (piezas)')
    assert costo_ladrillos_obtenido == costo_ladrillos_esperado, f"Prueba de costo de ladrillos fallida: Esperado {costo_ladrillos_esperado}, Obtenido {costo_ladrillos_obtenido}"
    print("Prueba de cálculo de costos de ladrillos: SI")

    area_mat = 9.0
    mat = generar_matriz_simbolica(area_mat)
    lado_esperado = 3
    assert len(mat) == lado_esperado and len(mat[0]) == lado_esperado, f"Prueba de matriz fallida"
    print("Prueba de generación de matriz: SI")
    print("--- Fin de Pruebas ---\n")


print("--- Calculadora de Materiales y Costos - Muro de Ladrillos (Online Python) ---")

pruebas()

largo_input = input("Ingrese el LARGO del muro en metros: ") # Cambié la etiqueta
alto_input = input("Ingrese el ALTO del muro en metros: ")
ancho_input = input("Ingrese el ANCHO (espesor) del muro en metros (Ej: 0.12, 0.15, 0.20): ") # Cambié la etiqueta

error_validacion = validar_datos(ancho_input, alto_input, largo_input) # Orden: ancho, alto, largo
if error_validacion:
    print(error_validacion)
else:
    ancho = float(ancho_input)
    alto = float(alto_input)
    largo = float(largo_input) 

    # Definir precios unitarios (en Bolsas y m³)
    precios_unitarios = {
        "Ladrillos (piezas)": 8.0,    # Precio por pieza
        "Cemento (bolsas)": 200.0,    # Precio por bolsa de 50kg (ejemplo)
        "Arena (m³)": 800.0           # Precio por m³
    }

    # Calcular área y volumen
    area_muro, volumen_muro = calcular_dimensiones(ancho, alto, largo)

    # Generar la matriz simbólica
    matriz_simbolica = generar_matriz_simbolica(area_muro)

    # Calcular materiales y costos
    materiales_necesarios, costo_final = calcular_materiales_y_costos(area_muro, volumen_muro, precios_unitarios)

    # Mostrar resultados
    mostrar_resultados(ancho, alto, largo, area_muro, volumen_muro, materiales_necesarios, costo_final, matriz_simbolica)

print("\n--- Fin del Cálculo ---")