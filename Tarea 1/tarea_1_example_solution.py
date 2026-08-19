def filtrar_vocales(cadena, bandera):
    """
    Filtra las vocales o consonantes de una cadena.

    Parámetros:
        cadena (str): Cadena de entrada.
        bandera (bool): True para vocales, False para consonantes.

    Retorna:
        tuple: Código de estado y cadena filtrada.
    """

    # Verificar que cadena sea un string
    if not isinstance(cadena, str):
        return -100, None

    # Verificar que la cadena no esté vacía
    if cadena == "":
        return -300, None

    # Verificar que la cadena no tenga más de 30 caracteres
    if len(cadena) > 30:
        return -400, None

    # Verificar que la cadena solo contenga letras
    if not cadena.isalpha():
        return -200, None

    # Verificar que bandera sea un booleano
    if not isinstance(bandera, bool):
        return -500, None

    vocales = "aeiouAEIOU"
    resultado = ""

    if bandera:
        # Obtener las vocales
        for caracter in cadena:
            if caracter in vocales:
                resultado += caracter
    else:
        # Obtener las consonantes
        for caracter in cadena:
            if caracter not in vocales:
                resultado += caracter
    print(resultado)
    return 0, resultado


def encontrar_extremos(lista_numeros):
    """
    Encuentra el mínimo y máximo de una lista de números.

    Parámetros:
        lista_numeros (list): Lista de números.

    Retorna:
        tuple: Código de estado, mínimo y máximo.
    """

    # Verificar que sea una lista
    if not isinstance(lista_numeros, list):
        return -600, None, None

    # Verificar que no esté vacía
    if len(lista_numeros) == 0:
        return -800, None, None

    # Verificar que no tenga más de 15 elementos
    if len(lista_numeros) > 15:
        return -900, None, None

    # Verificar que todos los elementos sean números
    for numero in lista_numeros:
        if isinstance(numero, bool) or not isinstance(numero, (int, float)):
            return -700, None, None

    minimo = min(lista_numeros)
    maximo = max(lista_numeros)

    print(minimo)
    print(maximo)
    return 0, minimo, maximo
