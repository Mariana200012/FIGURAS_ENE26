# --- CALCULADORA DE FIGURAS GEOMÉTRICAS ---

while True:
    print("\n      MENÚ DE FIGURAS")
    print("1. Cuadrado")
    print("2. Rectángulo")
    print("3. Triángulo")
    print("4. Círculo")
    print("5. Salir")
    
    opcion = input("\nElige una opción (1-5): ")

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
            
            area = (base * altura) / 2
            # Usamos Pitágoras para el tercer lado (hipotenusa)
            tercer_lado = (base**2 + altura**2)**0.5
            perimetro = base + altura + tercer_lado
            
            print(f"\nResultados para base {base} y altura {altura}:")
            print(f"-> Área: {area}")
            print(f"-> Perímetro: {perimetro:.2f}")

        elif opcion == "4":
            print("\n--- ÁREA Y PERÍMETRO DEL CÍRCULO ---")
            radio = float(input("Introduce el radio del círculo: "))
            # Fórmulas: Área = pi * r², Perímetro (Circunferencia) = 2 * pi * r
            pi = 3.1416
            area = pi * (radio ** 2)
            perimetro = 2 * pi * radio
            
            print(f"\nResultados para un radio de {radio}:")
            print(f"-> Área: {area:.2f}")
            print(f"-> Perímetro: {perimetro:.2f}")

        elif opcion == "5":
            print("**** BYE! ****")
            break
        
        else:
            print("Opción no válida, intenta de nuevo.")

    except ValueError:
        print("\n¡ERROR! Por favor, introduce solo números, no letras.")

    print("\n" + "="*30)