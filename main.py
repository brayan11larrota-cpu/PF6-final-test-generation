import requests

def dish_fetch(num):
    response = requests.get("https://api-colombia.com/api/v1/TypicalDish")
    comidas = response.json()

    for comida in comidas:
        if comida["id"] == num:
            return comida

    return None


def main():
    print("Bienvenido al menú de platos típicos de Colombia")

    while True:
        print("\n1. Consultar plato")
        print("2. Ver todos los platos")
        print("3. Salir")

        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            numero = int(input("Número del plato: "))
            resultado = dish_fetch(numero)

            if resultado:
                print("Nombre:", resultado["name"])
                print("Descripción:", resultado["description"])
                print("Ingredientes:", resultado["ingredients"])
            else:
                print("Plato no encontrado")

        elif opcion == "2":
            response = requests.get("https://api-colombia.com/api/v1/TypicalDish")
            comidas = response.json()

            for comida in comidas:
                print(comida["id"], comida["name"])

        elif opcion == "3":
            print("Gracias por visitar nuestro menú")
            break

        else:
            print("Opción no válida")


if __name__ == "__main__":
    main()