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

def ler_nota(mensagem):
    while True:
        entrada = input(mensagem).strip().replace(",", ".")
        try:
            nota = float(entrada)
        except ValueError:
            print("Digite uma nota numérica.")
            continue
        if not 0 <= nota <= 10:
            print("A nota deve estar entre 0 e 10.")
            continue
        return nota

nota = ler_nota("Nota: ")
print(f"Nota aceita: {nota:.2f}")