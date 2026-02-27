def menu():
    print("\n1) Suma")
    print("2) Resta")
    print("3) Multiplicación")
    print("4) División real")
    print("5) División entera")
    print("6) Módulo")
    print("7) Salir")

while True:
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
        print("Resultado:", a / b if b != 0 else "Error: división por cero")
    elif op == "5":
        print("Resultado:", int(a) // int(b) if b != 0 else "Error: división por cero")
    elif op == "6":
        print("Resultado:", int(a) % int(b) if b != 0 else "Error: división por cero")
    elif op == "7":
        print("Saliendo...")
        break
    else:
        print("Opción no válida")