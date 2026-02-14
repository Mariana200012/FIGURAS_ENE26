# --- CALCULADORA DE FIGURAS GEOMÉTRICAS ---

while True:

    print("      MENÚ DE FIGURAS")
    print("1. Cuadrado")
    print("2. Rectángulo")
    print("3. Salir")
    
    opcion = input("\nElige una opción (1-3): ")

    if opcion == "1":
        print("\n--- ÁREA Y PERÍMETRO DEL CUADRADO ---")
        lado = float(input("Introduce la medida del lado: "))
        area = lado ** 2
        perimetro = lado * 4
        print(f"\nResultados para un lado de {lado}:")
        print(f"-> Área: {area}")
        print(f"-> Perímetro: {perimetro}")

    elif opcion == "2":
        print("\n--- ÁREA Y PERÍMETRO DEL RECTÁNGULO ---")
        base = float(input("Introduce la base: "))
        altura = float(input("Introduce la altura: "))
        area = base * altura
        perimetro = 2 * (base + altura)
        print(f"\nResultados para base {base} y altura {altura}:")
        print(f"-> Área: {area}")
        print(f"-> Perímetro: {perimetro}")

    elif opcion == "3":
        print("**** BYE! ****")
        break
    
    else:
        print("Opción no válida, intenta de nuevo.")

    print("\n" + "="*30)