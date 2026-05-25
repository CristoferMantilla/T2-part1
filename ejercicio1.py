import random

def multiplos3(arreglo, x, y, max, min):
    if x > y:
        print(f"\nmaximo: {max} | minimo: {min}")
        print(f"promedio = {(max + min) / 2}")
        return
    else:
        num = arreglo[x]
        if num % 3 == 0:
            if num > max:
                max = num
            if num < min:
                min = num
                
        multiplos3(arreglo, x + 1, y, max, min)

tamaño = int(input("ingrese el tamaño del arreglo: "))

arreglo = []
for i in range(tamaño):
    arreglo.append(random.randint(10, 9999))

print(f"arreglo generado: {arreglo}")

multiplos3(arreglo, 0, tamaño - 1, -1, 99999)