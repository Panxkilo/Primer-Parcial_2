# Una empresa se dedica al almacenamiento y posterior distribución de materiales de
# construcción en el interior del país. Para ello cuentan con 7 depósitos en la Provincia de
# Buenos Aires, que generalmente se encuentran en las inmediaciones de las estaciones del
# ferrocarril: Haedo, Tigre, San Martín, Florencio Varela, Mercedes, Ezeiza y José León Suarez
# Los depósitos pueden almacenar 5 tipos diferentes de materiales de construcción: cemento,
# ladrillos, cal, arena, varillas de acero y pintura.
# La oficina central, recibe mensualmente una planilla de existencias donde se indican las
# existencias de cada material para cada depósito.
# Realizar un menú de opciones:
# 1. Obtener existencias: para ello deberá crear una función que cargue la existencia de
# cada material en todos los depósitos.
# 2. Calcular por cada depósito la cantidad total de elementos almacenados entre todos los
# materiales.
# 3. Retornar el nombre del material que almacenó menos elementos en cada depósito.
# 4. Retornar el depósito que almacenó la máxima cantidad de elementos de cada
# material. Reutilizar la función del punto 3.
# 5. Depósito con mayor recaudación, teniendo en cuenta que disponemos de un vector
# con los valores por elemento de cada material.
# 6. Cantidad de depósitos que hayan almacenado más de 50.000 elementos entre los 5
# materiales.


# 7. Porcentaje de elementos de cada material sobre el total de elementos almacenados.
# Además mostrar el nombre del elemento con el máximo porcentaje.
# 8. Generar un informe con la recaudación de cada depósito, ordenada de mayor a menor.
from Especificas import *
from Pedido_datos import *
def pedir_opcion_menu():
    '''
    - ¿que hace?:
        - muestra el menú y pide una opción válida del 1 al 8
    - ¿que recibe?
        - nada
    - ¿que retorna?
        - (str) la opción elegida por el usuario
    '''
    print("\n--- Menú ---")
    print("1. Cargar existencias")
    print("2. Calcular total por depósito")
    print("3. Material con menor cantidad por depósito")
    print("4. Depósito con máxima cantidad por material")
    print("5. Depósito con mayor recaudación")
    print("6. Cantidad de depósitos con más de 50.000 elementos")
    print("7. Porcentaje de elementos por material y máximo")
    print("8. Informe de recaudación ordenado")
    print("9. Salir")
    opcion = input("Seleccione una opción: ")
    return opcion

def menu():
    nombres_depositos = ["Haedo", "Tigre", "San Martín", "Florencio Varela", "Mercedes", "Ezeiza", "José León Suarez"]
    nombres_materiales = ["cemento", "ladrillos", "cal", "arena", "varillas de acero", "pintura"]
    valores_materiales = [100, 20, 50, 10, 200, 150]  
    matriz = crear_matriz_existencias()
    hay_datos = False
    menu = True

    while menu:
        opcion = pedir_opcion_menu()
        if opcion == "1":
            cargar_existencias(matriz, nombres_depositos, nombres_materiales)
            hay_datos = True
        elif opcion == "2":
            if hay_datos:
                total_por_deposito(matriz, nombres_depositos)
            else:
                print("Primero cargue existencias (opción 1).")
        elif opcion == "3":
            if hay_datos:
                material_menor_por_deposito(matriz, nombres_depositos, nombres_materiales)
            else:
                print("Primero cargue existencias (opción 1).")
        elif opcion == "4":
            if hay_datos:
                deposito_maximo_por_material(matriz, nombres_depositos, nombres_materiales)
            else:
                print("Primero cargue existencias (opción 1).")
        elif opcion == "5":
            if hay_datos:
                deposito_mayor_recaudacion(matriz, nombres_depositos, valores_materiales)
            else:
                print("Primero cargue existencias (opción 1).")
        elif opcion == "6":
            if hay_datos:
                cantidad_depositos_mas_50000(matriz)
            else:
                print("Primero cargue existencias (opción 1).")
        elif opcion == "7":
            if hay_datos:
                porcentaje_por_material(matriz, nombres_materiales)
            else:
                print("Primero cargue existencias (opción 1).")
        elif opcion == "8":
            if hay_datos:
                ordenar_recaudaciones_burbuja(calcular_recaudaciones(matriz, valores_materiales),nombres_depositos)
            else:
                print("Primero cargue existencias (opción 1).")
        elif opcion == "9":
            print("Saliendo...")
            menu = False
        else:
            print("Opción inválida. Ingrese un número del 1 al 9.")

menu()