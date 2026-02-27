n = input("Escribe un número entero: ").strip()
if n == n[::-1]:
    print(f"{n} es palíndromo")
else:
    print(f"{n} NO es palíndromo")