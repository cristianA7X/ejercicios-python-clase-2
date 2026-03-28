try:
    edad = int(input("Ingrese su edad: "))
    if edad >= 18:
        print("Es mayor de edad")
    else:
        print("Es menor de edad")
except ValueError:
    print("Error. Debe ingresar un número.")