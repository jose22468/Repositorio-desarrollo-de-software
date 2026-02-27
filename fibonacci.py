n = int(input("Escribe un entero >= 0 para generar la serie Fibonacci: "))
a, b = 0, 1
serie = []
for _ in range(n):
    serie.append(a)
    a, b = b, a + b
print("Serie Fibonacci (", n, "):", serie)