def menu():
    print("1) Suma")
    print("2) Resta")
    print("3) Multiplicación")
    print("4) División real")
    print("5) División entera")
    print("6) Módulo")
    print("7) Salir")

a = float(input("Primer número: "))
b = float(input("Segundo número: "))
menu()
op = input("Elige opción: ").strip()

if op == "1":
    print("Resultado:", a + b)
elif op == "2":
    print("Resultado:", a - b)
elif op == "3":
    print("Resultado:", a * b)
elif op == "4":
    if b != 0:
        print("Resultado:", a / b)
    else:
        print("Error: división por cero")
elif op == "5":
    if b != 0:
        print("Resultado:", int(a) // int(b))
    else:
        print("Error: división por cero")
elif op == "6":
    if b != 0:
        print("Resultado:", int(a) % int(b))
    else:
        print("Error: división por cero")
elif op == "7":
    print("Saliendo...")
else:
    print("Opción no válida")