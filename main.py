# main.py
from calculadora import Calculadora

def menu():
    print("\n--- Calculadora Simple ---")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Salir")
    return input("Selecciona una opción (1-5): ")

def ejecutar_calculadora():
    calc = Calculadora()
    
    while True:
        opcion = menu()
        
        if opcion == '5':
            print("¡Hasta luego!")
            break
        
        if opcion in ['1', '2', '3', '4']:
            try:
                # Pedimos los datos al usuario
                num1 = float(input("Ingresa el primer número: "))
                num2 = float(input("Ingresa el segundo número: "))
                
                if opcion == '1':
                    print(f"Resultado: {num1} + {num2} = {calc.sumar(num1, num2)}")
                elif opcion == '2':
                    print(f"Resultado: {num1} - {num2} = {calc.restar(num1, num2)}")
                elif opcion == '3':
                    print(f"Resultado: {num1} * {num2} = {calc.multiplicar(num1, num2)}")
                elif opcion == '4':
                    # Aquí el bloque try capturará si hay división por cero
                    print(f"Resultado: {num1} / {num2} = {calc.dividir(num1, num2)}")
            
            except ValueError as e:
                # Captura tanto errores de letras en vez de números como la división por cero
                print(f"Error: {e}")
            except Exception as e:
                print(f"Ocurrió un error inesperado: {e}")
        else:
            print("Opción no válida, intenta de nuevo.")

if __name__ == "__main__":
    ejecutar_calculadora()
