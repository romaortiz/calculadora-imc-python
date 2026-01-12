"""
Calculadora de Índice de Masa Corporal (IMC)
Este programa calcula el IMC de una persona y proporciona una clasificación
según los estándares de salud. Además, guarda un registro de los cálculos realizados.
"""

# Importación de biblioteca para trabajar con fechas
from datetime import datetime


def calcular_imc(peso_kg: float, altura_m: float) -> float:
    """
    Calcula el Índice de Masa Corporal (IMC)

    Args:
        peso_kg (float): Peso en kilogramos
        altura_m (float): Altura en metros

    Returns:
        float: Valor del IMC calculado
    """
    imc = peso_kg / (altura_m ** 2)
    return imc


def clasificar_imc(imc: float) -> str:
    """
    Clasifica el IMC según los estándares de la OMS

    Args:
        imc (float): Valor del IMC a clasificar

    Returns:
        str: Clasificación del IMC
    """
    if imc < 18.5:
        return "Bajo peso"
    elif 18.5 <= imc < 25.0:
        return "Peso normal"
    elif 25.0 <= imc < 30.0:
        return "Sobrepeso"
    elif 30.0 <= imc < 35.0:
        return "Obesidad grado I"
    elif 35.0 <= imc < 40.0:
        return "Obesidad grado II"
    else:
        return "Obesidad grado III"


def validar_datos_usuario(nombre: str, edad: int, peso: float, altura: float) -> bool:
    """
    Valida los datos ingresados por el usuario

    Args:
        nombre (str): Nombre del usuario
        edad (int): Edad en años
        peso (float): Peso en kilogramos
        altura (float): Altura en metros

    Returns:
        bool: True si todos los datos son válidos
    """
    # Validación de tipos y rangos
    es_valido = True

    if not isinstance(nombre, str) or len(nombre.strip()) == 0:
        print("Error: El nombre debe ser una cadena de texto no vacía")
        es_valido = False

    if not isinstance(edad, int) or edad <= 0 or edad > 120:
        print("Error: La edad debe ser un número entero entre 1 y 120")
        es_valido = False

    if not isinstance(peso, (int, float)) or peso <= 0 or peso > 300:
        print("Error: El peso debe ser un número positivo menor a 300 kg")
        es_valido = False

    if not isinstance(altura, (int, float)) or altura <= 0 or altura > 2.5:
        print("Error: La altura debe ser un número positivo menor a 2.5 m")
        es_valido = False

    return es_valido


def guardar_registro(nombre: str, edad: int, imc: float, clasificacion: str) -> None:
    """
    Guarda un registro del cálculo en un archivo de texto

    Args:
        nombre (str): Nombre del usuario
        edad (int): Edad en años
        imc (float): Valor del IMC calculado
        clasificacion (str): Clasificación del IMC
    """
    fecha_actual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    registro = {
        "fecha": fecha_actual,
        "nombre": nombre,
        "edad": edad,
        "imc": round(imc, 2),
        "clasificacion": clasificacion
    }

    # Escribir en archivo
    with open("registro_imc.txt", "a", encoding="utf-8") as archivo:
        archivo.write(f"Fecha: {registro['fecha']}\n")
        archivo.write(f"Nombre: {registro['nombre']}\n")
        archivo.write(f"Edad: {registro['edad']} años\n")
        archivo.write(f"IMC: {registro['imc']}\n")
        archivo.write(f"Clasificación: {registro['clasificacion']}\n")
        archivo.write("-" * 40 + "\n")

    print(f"Registro guardado exitosamente en 'registro_imc.txt'")


def main():
    """Función principal del programa"""

    # Banner de bienvenida
    print("=" * 50)
    print("CALCULADORA DE ÍNDICE DE MASA CORPORAL (IMC)")
    print("=" * 50)

    # Variables para control del programa
    continuar_calculando = True

    # Historial de cálculos
    historial_calculos = []

    while continuar_calculando:
        print("\n--- Nuevo Cálculo ---")

        # Solicitud de datos al usuario
        nombre_completo = input("Ingrese su nombre completo: ")

        try:
            edad_anios = int(input("Ingrese su edad en años: "))
            peso_kilogramos = float(input("Ingrese su peso en kilogramos: "))
            altura_metros = float(input("Ingrese su altura en metros (ej: 1.75): "))
        except ValueError:
            print("Error: Por favor ingrese valores numéricos válidos")
            continue

        # Validación de datos
        if not validar_datos_usuario(nombre_completo, edad_anios, peso_kilogramos, altura_metros):
            print("Por favor, corrija los datos e intente nuevamente.")
            continue

        # Cálculo del IMC
        imc_calculado = calcular_imc(peso_kilogramos, altura_metros)
        clasificacion_imc = clasificar_imc(imc_calculado)

        # Mostrar resultados
        print("\n" + "=" * 50)
        print("RESULTADOS DEL CÁLCULO")
        print("=" * 50)
        print(f"Nombre: {nombre_completo}")
        print(f"Edad: {edad_anios} años")
        print(f"Peso: {peso_kilogramos} kg")
        print(f"Altura: {altura_metros} m")
        print(f"IMC calculado: {imc_calculado:.2f}")
        print(f"Clasificación: {clasificacion_imc}")
        print("=" * 50)

        # Tabla de referencia
        print("\nTabla de Referencia IMC (OMS):")
        print("Bajo peso: IMC < 18.5")
        print("Peso normal: 18.5 ≤ IMC < 25.0")
        print("Sobrepeso: 25.0 ≤ IMC < 30.0")
        print("Obesidad grado I: 30.0 ≤ IMC < 35.0")
        print("Obesidad grado II: 35.0 ≤ IMC < 40.0")
        print("Obesidad grado III: IMC ≥ 40.0")

        # Guardar en historial
        calculo_actual = {
            "nombre": nombre_completo,
            "imc": round(imc_calculado, 2),
            "clasificacion": clasificacion_imc
        }
        historial_calculos.append(calculo_actual)

        # Preguntar si desea guardar el registro
        guardar_registro_opcion = input("\n¿Desea guardar este cálculo en el registro? (s/n): ").lower()
        if guardar_registro_opcion == 's':
            guardar_registro(nombre_completo, edad_anios, imc_calculado, clasificacion_imc)

        # Preguntar si desea realizar otro cálculo
        otra_vez = input("\n¿Desea realizar otro cálculo? (s/n): ").lower()
        continuar_calculando = (otra_vez == 's')

    # Mostrar resumen al finalizar
    if historial_calculos:
        print("\n" + "=" * 50)
        print("RESUMEN DE CÁLCULOS REALIZADOS")
        print("=" * 50)
        for i, calculo in enumerate(historial_calculos, 1):
            print(f"{i}. {calculo['nombre']}: IMC = {calculo['imc']} ({calculo['clasificacion']})")

    print("\n¡Gracias por usar la Calculadora de IMC!")
    print("Recuerde que el IMC es solo una referencia y debe consultar con un profesional de la salud.")


# Punto de entrada del programa
if __name__ == "__main__":
    main()