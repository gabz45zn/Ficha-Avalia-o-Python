n1 = int(input("Digite o primeiro numero :"))
n2 = int(input("Digite o segundo numero :"))
valor_final = 0

print("--------------------------------------------")
print("Se deseja somar os numeros digite [1] ")
print("Se deseja subtrair os numeros digite [2] ")
print("Se deseja multiplicar os numeros digite [3] ")
print("Se deseja dividir os numeros digite [4] ")
print("--------------------------------------------")

opcao = int(input("Escolha o cálculo :"))

match opcao :
    case 1:
        valor_final = n1 + n2
    case 2:
        valor_final = n1 - n2
    case 3:
        valor_final = n1 * n2
    case 4:
        valor_final = n1 / n2

print("O SEU CÁLCULO DEU {}!!!" .format(valor_final))