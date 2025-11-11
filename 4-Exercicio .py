valor = 0
viagem = 400
alojamento = 200
alimentacao = 150
museu = 50

print("--------------------")
print("        MENU        ")
print("--------------------")
print(" [1] Viagem a Paris ")
print(" [2] Viagem a Paris / Alojamento")
print(" [3] Viagem a Paris / Alojamento / Alimentação")
print(" [4] Viagem a Paris / Alojamento / Museus")
print(" [5] Cancelar!")

opcao = int(input("Escolha uma das opções a cima :"))

match opcao :
    case 1:
        valor = viagem
    case 2:
        valor = viagem + alojamento
    case 3:
        valor = viagem + alojamento + alimentacao
    case 4:
        valor = viagem + alimentacao + museu
    case _:
        print("Opção inválida!")
        valor = 0

print("Boa Escolha!!!")
print("A sua viagem ficará a {}€" .format(valor))


