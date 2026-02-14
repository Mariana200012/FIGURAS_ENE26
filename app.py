# --- CALCULADORA DE FIGURAS GEOMÉTRICAS ---

while True:
    print("\n      MENÚ DE FIGURAS")
    print("1. Cuadrado")
    print("2. Rectángulo")
    print("3. Triángulo")
    print("4. Salir")
    
    opcion = input("\nElige una opción (1-4): ")

    try:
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
            print("\n--- ÁREA Y PERÍMETRO DEL TRIÁNGULO ---")
            base = float(input("Introduce la base: "))
            altura = float(input("Introduce la altura: "))
            # Para el perímetro de un triángulo equilátero o base simple:
            lado_a = float(input("Introduce el lado A: "))
            lado_b = float(input("Introduce el lado B: "))
            
            area = (base * altura) / 2
            perimetro = base + lado_a + lado_b
            
            print(f"\nResultados:")
            print(f"-> Área: {area}")
            print(f"-> Perímetro: {perimetro}")

        elif opcion == "4":
            print("**** BYE! ****")
            break
        
        else:
            print("Opción no válida, intenta de nuevo.")

    except ValueError:
        print("\n¡ERROR! Por favor, introduce solo números, no letras.")

    print("\n" + "="*30)