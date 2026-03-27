
def convertir_moneda(dinero_usd, tasa):
    return dinero_usd / tasa


cantidad = float(input("Ingresa tu dinero en USD: "))

print("\nElige el país que visitarás:\n")
print("1. México (1 MXN = 0.056 USD)")
print("2. Colombia (1 COP = 0.00027 USD)")
print("3. Europa - Euro (1 EUR = 1.15 USD)")
print("4. Brasil (1 BRL = 0,19 USD)")

opcion = input("\nSelecciona una opción: ")

if opcion == "1":
    tasa_cambio = 0.056
    pais = "México"

elif opcion == "2":
    tasa_cambio = 0.00027
    pais = "Colombia"

elif opcion == "3":
    tasa_cambio = 1.15
    pais = "Europa (Euro)"

elif opcion == "4":
    tasa_cambio = 0,19
    pais = "Brasil"

else:
    print("Opción inválida.")
    exit()

resultado_final = convertir_moneda(cantidad, tasa_cambio)

print("\nPaís seleccionado:", pais)
print("Dinero convertido:", resultado_final)