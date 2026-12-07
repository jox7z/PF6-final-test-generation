import json 
import requests 


def mostrar_informacion_menu():
  response = requests.get("https://api-colombia.com/api/v1/TypicalDish")
  TypicalDish = json.loads(response.content)

  print("------------PLATOS TIPICOS------------")
  for TypicalDish in TypicalDish:

    print("ID", TypicalDish["id"])
    print("Nombre:", TypicalDish["name"])
    print("Descripción:", TypicalDish["description"])


    print("------------------------------")

def dish_fetch(id=None):

    if id is None:
        response = requests.get("https://api-colombia.com/api/v1/TypicalDish")
    else:
        response = requests.get(f"https://api-colombia.com/api/v1/TypicalDish/{id}")

    if response.status_code == 200:
        TypicalDish = json.loads(response.content)
        return TypicalDish

    else:
        print("ERROR: No se encontró el plato típico.")
        return None

def buscar_plato_por_nombre():
   TypicalDish = dish_fetch()

   busqueda = input("Ingrese el nombre o el ID del plato típico que desea buscar: ")

   for dish in TypicalDish:
       if str(dish["id"]) == busqueda or busqueda.lower() == dish["name"].lower():
          print("------------PLATO ENCONTRADO------------")
          print("ID", dish["id"])
          print("Nombre:", dish["name"])
          print("Descripción:", dish["description"])
          print("------------------------------")
          return

def main():
  while True:
    print("-------------Bienvenido a restaurante los platos tipicos-------------\n")

    print("1. Mostrar todos los platos típicos")
    print("2. Buscar un plato típico por codigo o nombre")
    print("3. Salir")
    print("------------------------------")

    opcion = input("Ingrese el número de la opción deseada: ")

    if opcion == "1":
        mostrar_informacion_menu()
    elif opcion == "2":
        buscar_plato_por_nombre()
    elif opcion == "3":
        print("Saliendo del programa...")
        break
    else:
        print("Opción inválida. Por favor, seleccione una opción válida.")

if __name__=="__main__":
    main()