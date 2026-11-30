try:
    nota = float(input("Nota: "))
except ValueError:
    print("Você precisa digitar um número.")
else:
    print(f"Número recebido: {nota:.1f}")