# --- CALCULADORA DE FIGURAS GEOMÉTRICAS ---

print("     ÁREA DEL CUADRADO        ")

lado = float(input("Introduce la medida del lado: "))

area = lado ** 2
perimetro = lado * 4

print(f"\nResultados para un lado de {lado}:")
print(f"-> Área: {area}")
print(f"-> Perímetro: {perimetro}")
print("\n" + "="*30)