def es_entero_positivo(texto):
    '''
    - ¿que hace?:
        - valida si el texto representa un número entero no negativo 
    - ¿que recibe?
        - texto (str)
    - ¿que retorna?
        - (bool) True si es entero >= 0, False en caso contrario
    '''
    if len(texto) == 0:
        return False
    for c in texto:
        if ord(c) < ord('0') or ord(c) > ord('9'):
            return False
    return True

def pedir_int_positivo(mensaje):
    '''
    - pide un número entero no negativo 
    '''
    valido = False
    valor = 0
    while valido == False:
        texto = input(mensaje)
        if es_entero_positivo(texto):
            valor = 0
            for c in texto: 
                valor = valor * 10 + (ord(c) - ord('0'))
            valido = True
        else:
            print("Error: ingrese un número entero no negativo.")
    return valor