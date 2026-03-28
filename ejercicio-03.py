sueldo_enero_a_junio = 300 * 6
sueldo_julio_a_octubre = 500 * 4
sueldo_noviembre_y_diciembre = 700 * 2

sueldo_promedio = (sueldo_enero_a_junio + sueldo_julio_a_octubre + sueldo_noviembre_y_diciembre) / 12
print(sueldo_promedio)

if sueldo_promedio < 300:
    print(f"El sueldo es de {sueldo_promedio:,.2f}USD")
    print("El sueldo es bajo")
elif sueldo_promedio >= 300 and sueldo_promedio <= 900:
    print(f"El sueldo es de {sueldo_promedio:,.2f}USD")
    print("El sueldo es normal")
else:
    print(f"El sueldo es de {sueldo_promedio:,.2f}USD")
    print("El sueldo es alto")


