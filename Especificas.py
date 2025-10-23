from Pedido_datos import *
def crear_matriz_existencias():
    '''
    - crea e inicializa la matriz 7x6 (7 depósitos x 6 materiales) en 0
    '''
    return [[0 for _ in range(6)] for _ in range(7)]

def cargar_existencias(matriz, nombres_depositos, nombres_materiales):
    '''
    - carga las existencias de cada material en cada deposito de manera secuencial
    '''
    for dep in range(7):
        print("\n--- Carga del deposito:", nombres_depositos[dep], "---")
        for mat in range(6):
            valor = pedir_int_positivo(f"Ingrese cantidad de {nombres_materiales[mat]}: ")
            matriz[dep][mat] = valor
    print(">> Carga completa.")

def total_por_deposito(matriz, nombres_depositos):
    '''
    - calcula total de elementos por deposito 
    '''
    for dep in range(7):
        total = 0
        for mat in range(6):
            total = total + matriz[dep][mat] 
        print(f"Depósito {nombres_depositos[dep]} tiene {total} materiales en total.")

def material_menor_por_deposito(matriz, nombres_depositos, nombres_materiales):
    '''
    - retorna el material con menor cantidad por depoito
    '''
    for dep in range(7):
        menor = matriz[dep][0]
        indice_material_menor = 0
        for mat in range(1,6):
            if matriz[dep][mat] < menor:
                menor = matriz[dep][mat]
                indice_material_menor = mat
        print(f"En {nombres_depositos[dep]}, el material con menor cantidad es {nombres_materiales[indice_material_menor]} ({menor} unidades).")

def deposito_maximo_por_material(matriz, nombres_depositos, nombres_materiales):
    '''
    - retorna el deposito que almacena más de cada material
    '''
    for mat in range(6):
        mayor = matriz[0][mat]
        indice_mayor_dep = 0
        for dep in range(1,7):
            if matriz[dep][mat] > mayor:
                mayor = matriz[dep][mat]
                indice_mayor_dep = dep
        print(f"El depósito con más {nombres_materiales[mat]} es {nombres_depositos[indice_mayor_dep]} ({mayor} unidades).")

def deposito_mayor_recaudacion(matriz, nombres_depositos, valores_materiales):
    '''
    - calcula recaudación de cada deposito 
    - retorna e imprime el deposito con mayor recaudación
    '''
    mayor = -1
    indice_mayor_dep = 0

    for dep in range(7):
        total = 0
        for mat in range(6):
            total = total + matriz[dep][mat] * valores_materiales[mat]  
        if total > mayor:
            mayor = total
            indice_mayor_dep = dep

    print(f"El deposito con mayor recaudación es {nombres_depositos[indice_mayor_dep]} con {mayor}.")
    
def cantidad_depositos_mas_50000(matriz):
    '''
    - cuenta depositos con más de 50.000 elementos
    '''
    contador = 0
    for dep in range(7):
        total_dep = 0
        for mat in range(6):
            total_dep = total_dep + matriz[dep][mat]
        if total_dep > 50000:
            contador += 1
    print(f"Cantidad de depósitos con más de 50.000 elementos: {contador}")

def porcentaje_por_material(matriz, nombres_materiales):
    '''
    - calcula porcentaje de cada material sobre el total de elementos 
    - muestra material con mayor porcentaje
    '''

    total_general = 0
    for dep in range(7):
        for mat in range(6):
            total_general = total_general + matriz[dep][mat]

    porcentajes = [0]*6
    for mat in range(6):
        total_mat = 0
        for dep in range(7):
            total_mat = total_mat + matriz[dep][mat]  

        porcentajes[mat] = total_mat / total_general * 100
        print(f"{nombres_materiales[mat]}: {porcentajes[mat]:.2f}%")

    mayor_porcentaje = 0
    for i in range(1,6):
        if porcentajes[i] > porcentajes[mayor_porcentaje]:
            mayor_porcentaje = i
    print(f"Material con mayor porcentaje: {nombres_materiales[mayor_porcentaje]} ({porcentajes[mayor_porcentaje]:.2f}%)")

def calcular_recaudaciones(matriz, valores_materiales):
    '''
    - calcula recaudación de cada depósito 
    - retorna lista de 7 elementos con la recaudación de cada depósito
    '''
    recaudaciones = [0]*7  
    for dep in range(7):
        total = 0
        for mat in range(6):
            total = total + matriz[dep][mat] * valores_materiales[mat]  
        recaudaciones[dep] = total
    return recaudaciones

def ordenar_recaudaciones_burbuja(recaudaciones, nombres_depositos):
    '''
    - recibe lista de recaudaciones y lista de nombres de depósitos
    - ordena de mayor a menor usando burbujeo
    - imprime informe
    '''
    n = len(recaudaciones)
    indices = list(range(n)) 

    for i in range(n-1):
        for j in range(n-1-i):
            if recaudaciones[j] < recaudaciones[j+1]:
                recaudaciones[j], recaudaciones[j+1] = recaudaciones[j+1], recaudaciones[j]
                indices[j], indices[j+1] = indices[j+1], indices[j]

    print("\n--- Informe de recaudación por depósito (de mayor a menor) ---")
    for k in range(n):
        print(f"{nombres_depositos[indices[k]]}: {recaudaciones[k]}")

