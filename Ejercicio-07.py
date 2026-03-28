entrada = input("Indique el rol que le corresponde: ")
rol = entrada.lower()

print()

if rol == "admin" or rol == "profesor":
    print(f"*SU ROL ES {rol}*")
    clave = input("Ingrese la contraseña: ")
    if clave == "1234":
        print("***BIENVENIDO***")
    else:
        print("Contraseña incorrecta. Ingrésela nuevamente")
else:
    print("Rol desconocido")