def Conta():
    try:
        total = float(input("Total: "))
        pessoas = int(input("Quantidade de pessoas: "))
        valor = total / pessoas
    except ValueError:
        print("Digite números nos formatos solicitados.")
    except ZeroDivisionError:
        print("Não é possível dividir por zero pessoas.")
    else:
        print(f"Valor por pessoa: R${valor:.2f}")
def nota():
    try:
        nota = float(input("Nota: "))
    except ValueError:
        print("Você precisa digitar um número.")
    else:
        print(f"Número recebido: {nota:.2f}")
Conta()
nota()