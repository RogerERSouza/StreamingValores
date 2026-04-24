from datetime import datetime
from leitura import ler

dados = ler()

valores = list(dados.keys())

def menu():
    print("Horário de acesso: ")
    print("1- Netflix")
    print("2- Spotify")
    print("3- Amazon Prime Video")
    print("4- Disney Plus")
    print("5- HBO Max")
    print("6- Youtube Premium")

    opcao = int(input("Escolha o streaming: "))

    match opcao:
        case 1 | 2 | 3 | 4 | 5 | 6:
            streaming = valores[opcao - 1]
            preco = dados[streaming]
            print(f"{streaming}: {preco}")
        case _:
            print("Opção inválida")