def processa_numeros(numeros):
    for num in numeros:
        if num == 0:
            break
        if num < 0:
            continue
        if num % 2 == 0:
            return num * 2

lista = [3, -1, 5, -7, 8, 0, 4]
resultado = processa_numeros(lista)
print(resultado)