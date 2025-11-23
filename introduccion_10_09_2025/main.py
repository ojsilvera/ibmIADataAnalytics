# Menú sencillo en Python
def mostrar_menu():
	print("\n--- Menú Principal ---")
	print("1. Tema")
	print("2. Dataset")
	print("3. Información")
	print("4. Lista de prompts")
	print("0. Salir")

def main():
	while True:
		mostrar_menu()
		opcion = input("Elige una opción: ")
		if opcion == "1":
			print("\nHas seleccionado: Tema")
		elif opcion == "2":
			print("\nHas seleccionado: Dataset")
		elif opcion == "3":
			print("\nHas seleccionado: Información")
		elif opcion == "4":
			print("\nHas seleccionado: Lista de prompts")
		elif opcion == "0":
			print("\nSaliendo del menú. ¡Hasta luego!")
			break
		else:
			print("\nOpción no válida. Intenta de nuevo.")

	main()
