edad = float(input("¿QUE EDAD TIENES?"))

if edad <= 10:
    print("ERES MENOR DE EDAD")
else:
    if edad <= 17.99:
        print("ERES UN ADOLESCENTE")
    else:
        if edad > 17.99:
            print("ERES MAYOR DE EDAD")

     