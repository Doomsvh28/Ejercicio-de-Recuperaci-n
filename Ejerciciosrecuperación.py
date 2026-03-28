#Algoritmo Bubble Sort
numeros = []
n = int(input("¿Cuántos números desea ingresar?: "))
for i in range(n):
    num = int(input(f"Ingrese número {i+1}: "))
    numeros.append(num)
print(f"Lista original: {numeros}")
#aplicar Bubble sort (algoritmo)
for i in range(len(numeros)):
    for j in range (len(numeros)-1):
        if numeros [j]> numeros [j+1]:
            numeros [j], numeros [j+1]= numeros [j+1], numeros [j]
print(f"Lista ordenada: {numeros}")