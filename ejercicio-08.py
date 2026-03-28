try:
    anio = int(input("Ingrese el año: "))
    
    if anio % 400 == 0 or (anio % 4 == 0 and anio % 100 != 0):
        print(f"El año {anio} es un año bisiesto")
    else:
        print(f"El año {anio} NO es un año bisiesto")
except ValueError:
    print("Error. Debe ingresar un dato válido")       