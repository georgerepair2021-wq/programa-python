# =================================================================
# Problema 1: Evaluación de compromiso de sesiones de clientes
# Estudiante: Jorge Luis Mieles
# Curso: Fundamentos de Programación
# Código del Curso: 213022
# =================================================================

# PASO 1: Definición de la función (módulo) para clasificar
def clasificar_compromiso(duracion, clics):
    # Todo esto lleva 4 espacios de sangría porque está dentro de la función
    if duracion > 180 and clics > 8:
        resultado = "Alto"
    elif duracion < 60 or clics < 3:
        resultado = "Bajo"
    else:
        resultado = "Medio"
        
    return resultado

# PASO 2: Datos iniciales representados en una matriz básica (lista de listas)
# El formato de cada fila es: [ID Cliente, Duración (segundos), Eventos Clics]
matriz_sesiones = [
    ["CLI-JORGE MIELES", 200, 10],
    ["CLI-MARIA CAMILA", 45, 5],
    ["CLI-JUAN GUILLERMO", 120, 5],
    ["CLI-SOFIA RODRIGUEZ", 150, 2],
    ["CLI-ANDRES TORRES", 250, 12]
]

# PASO 3: Imprimir el encabezado del informe
print("INFORME DE COMPROMISO DE SESIONES DE CLIENTES")
print("TRABAJO FINAL DE INGENIERIA")

# PASO 4: Recorrer la matriz fila por fila usando un ciclo FOR
for fila in matriz_sesiones:
    # Extraer los datos de las posiciones de la fila actual
    id_cliente = fila[0]
    duracion = fila[1]
    clics = fila[2]
    
    # Evaluar los datos llamando a la función
    compromiso = clasificar_compromiso(duracion, clics)
    
    # Mostrar en pantalla el resultado final de la sesión
    print("Cliente:", id_cliente, "| Duracion:", duracion, "| Clics:", clics, "| Compromiso:", compromiso)