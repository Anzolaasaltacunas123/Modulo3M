a=int(input("Ingrese los valores"))
b=int(input("Ingrese los valores"))
list=[1, 2, 3, 4]
ing=int(input("1.Suma, 2.Resta, 3.Multiplicacion, 4.Division: "))
if ing == list[0]:
    print("Seleccionaste Suma")
    print(b+a)
elif ing == list[1]:
    print("Seleccionaste Resta")
    print(b-a)
elif ing == list[2]:
    print("Seleccionaste Multiplicacion")
    print(b*a)
elif ing == list[3]:
    print("Seleccionaste Division")
    print(b/a)
else:
    print("Opción no válida")