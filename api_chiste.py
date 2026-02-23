import requests

print("📡 Conectando al servidor de chistes...")


url = "https://official-joke-api.appspot.com/random_joke"

def chistes_random():

    respuesta = requests.get(url)

    if respuesta.status_code == 200:
        datos = respuesta.json()

        print("\n" + datos["setup"])
        print(datos["punchline"])
    else:
        print(f"El servidor respondio con un error: {respuesta.status_code}")

while True:
    print("\n=== Los mejores chistes random ===")
    print("Enter para siguiente chiste")
    print("2) Salir del programa")

    try:
        option = input("Selecciona una opcion: ")

        if option == "":
            print("Conectando al servidor...")
            chistes_random()
        elif option.lower() == "salir" or option == "2":
            print("¡Nos vemos!")
            break
        else:
            print("No entendi esa opción. Preciona Enter o escribe 'salir'.")

    except requests.exceptions.ConnectionError:
        # Este error salta si estás sin internet o la URL no existe
        print("❌ Error: No tienes conexión a Internet.")
