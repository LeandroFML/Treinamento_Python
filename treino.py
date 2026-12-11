#Ajudando o doutor:
#
# email = input("Digite seu email: ")
# nota = float(input("Digite sua nota: "))
#
# if nota >= 8.5:
#     print("ENVIANDO CONVITE")

#******************************

#Com que roupa eu vou:
# valor = int(input("Digite o valor da compra: "))
# cupom = input("Digite o cupom: ")
#
# if cupom == "NIVER10":
#     valor = valor * 0.9
#     print(f"Desconto aplicado, valor da compra {valor}")
# else:
#     print("Sem desconto")

#**********************************************

#Essa eu sabia com as maçãs
# import math
#
# A = float(input("Digite o número A: "))
# B = float(input("Digite o número B: "))
# C = float(input("Digite o número C: "))
#
# delta = B**2 - 4 * A * C
#
# if delta > 0:
#     x1 = (-B + math.sqrt(delta))/(2*A)
#     x2 = (-B - math.sqrt(delta))/(2*A)
#     print(f"X1: {x1}")
#     print(f"X2: {x2}")
# elif delta == 0:
#     x = (-B + math.sqrt(delta))/(2*A)
#     print(f"X: {x}")
# else:
#     print("Não existem valores reais para X")

# *********************************************

#Batimentos cardiácos:

# BPM = int(input("Me fale o seu numero de batimentos por minuto: "))
# idade = int(input("ME fale a sua idade: "))
#
# if idade <= 2:
#     if BPM >= 120 and BPM <= 140:
#         print("Frequencia correta")
#     else:
#         if BPM < 120:
#             print("Frequencia abaixo")
#         else:
#             print("Frequencia acima")
#
#
# if idade >= 8 and idade <= 17:
#     if BPM >= 80 and BPM <= 100:
#         print("Frequencia correta")
#     else:
#         if BPM < 80:
#             print("Frequencia abaixo")
#         else:
#             print("Frequencia acima")
#
# if idade <= 60:
#     if BPM >= 70 and BPM <= 80:
#         print("Frequencia correta")
#     else:
#         if BPM < 70:
#             print("Frequencia abaixo")
#         else:
#             print("Frequencia acima")
# #
# if idade >60 :
#     if BPM >= 50 and BPM <= 60:
#         print("Frequencia correta")
#     else:
#         if BPM < 50:
#             print("Frequencia abaixo")
#         else:
#             print("Frequencia acima")


# *****************************************************************************************************************

# Descontos na viagem:
#
# valor_bruto = float(input("Digite o valor bruto da viagem: "))
# categoria = input("Digite a categoria da viagem: ")
# viajantes = int(input("Digite a quantidade de viajantes: "))
#
# if categoria == "economica" and viajantes ==2:
#     valor_desconto = valor_bruto * 0.97
#     print(f"Valor bruto: {valor_bruto}")
#     print(f"Valor do desconto: {valor_bruto - valor_desconto}")
#     print(f"Valor liquido: {valor_desconto}")
#     print(f"Valor médio por viajante: {valor_desconto / viajantes}")
# elif categoria == "economica" and viajantes ==3:
#     valor_desconto = valor_bruto * 0.96
#     print(f"Valor bruto: {valor_bruto}")
#     print(f"Valor do desconto: {valor_bruto - valor_desconto}")
#     print(f"Valor liquido: {valor_desconto}")
#     print(f"Valor médio por viajante: {valor_desconto / viajantes}")
# elif categoria == "economica" and viajantes >=4:
#     valor_desconto = valor_bruto * 0.95
#     print(f"Valor bruto: {valor_bruto}")
#     print(f"Valor do desconto: {valor_bruto - valor_desconto}")
#     print(f"Valor liquido: {valor_desconto}")
#     print(f"Valor médio por viajante: {valor_desconto / viajantes}")
# elif categoria == "executiva" and viajantes ==2:
#     valor_desconto = valor_bruto * 0.95
#     print(f"Valor bruto: {valor_bruto}")
#     print(f"Valor do desconto: {valor_bruto - valor_desconto}")
#     print(f"Valor liquido: {valor_desconto}")
#     print(f"Valor médio por viajante: {valor_desconto / viajantes}")
# elif categoria == "executiva" and viajantes ==3:
#     valor_desconto = valor_bruto * 0.93
#     print(f"Valor bruto: {valor_bruto}")
#     print(f"Valor do desconto: {valor_bruto - valor_desconto}")
#     print(f"Valor liquido: {valor_desconto}")
#     print(f"Valor médio por viajante: {valor_desconto / viajantes}")
# elif categoria == "executiva" and viajantes >=4:
#     valor_desconto = valor_bruto * 0.92
#     print(f"Valor bruto: {valor_bruto}")
#     print(f"Valor do desconto: {valor_bruto - valor_desconto}")
#     print(f"Valor liquido: {valor_desconto}")
#     print(f"Valor médio por viajante: {valor_desconto / viajantes}")
# elif categoria == "Primeira Classe" and viajantes ==2:
#     valor_desconto = valor_bruto * 0.90
#     print(f"Valor bruto: {valor_bruto}")
#     print(f"Valor do desconto: {valor_bruto - valor_desconto}")
#     print(f"Valor liquido: {valor_desconto}")
#     print(f"Valor médio por viajante: {valor_desconto / viajantes}")
# elif categoria == "Primeira Classe" and viajantes ==3:
#     valor_desconto = valor_bruto * 0.85
#     print(f"Valor bruto: {valor_bruto}")
#     print(f"Valor do desconto: {valor_bruto - valor_desconto}")
#     print(f"Valor liquido: {valor_desconto}")
#     print(f"Valor médio por viajante: {valor_desconto / viajantes}")
# elif categoria == "Primeira Classe" and viajantes >=4:
#     valor_desconto = valor_bruto * 0.80
#     print(f"Valor bruto: {valor_bruto}")
#     print(f"Valor do desconto: {valor_bruto - valor_desconto}")
#     print(f"Valor liquido: {valor_desconto}")
#     print(f"Valor médio por viajante: {valor_desconto / viajantes}")
#****************************************************************************

#Contagem de votos videogame
#
# p = 0
# x = 0
# n = 0
#
#
# M1 = int(input("Em qual você vota: \n1- Playstation\n2- Xbox\n3-Nintendo\n"))
# if M1 == 1:
#     p = p +1
# elif M1 == 2:
#     x = x +1
# elif M1 == 3:
#     n = n+1
# else:
#     print("Voto não consta na lista")
#
# M2 = int(input("Em qual você vota: \n1- Playstation\n2- Xbox\n3-Nintendo\n"))
# if M2 == 1:
#     p = p +1
# elif M2 == 2:
#     x = x +1
# elif M2 == 3:
#     n = n+1
# else:
#     print("Voto não consta na lista")
# M3 = int(input("Em qual você vota: \n1- Playstation\n2- Xbox\n3-Nintendo\n"))
# if M3 == 1:
#     p = p +1
# elif M3 == 2:
#     x = x +1
# elif M3 == 3:
#     n = n+1
# else:
#     print("Voto não consta na lista")
# M4 = int(input("Em qual você vota: \n1- Playstation\n2- Xbox\n3-Nintendo\n"))
# if M4== 1:
#     p = p +1
# elif M4 == 2:
#     x = x +1
# elif M4 == 3:
#     n = n+1
# else:
#     print("Voto não consta na lista")
# M5 = int(input("Em qual você vota: \n1- Playstation\n2- Xbox\n3-Nintendo\n"))
# if M5 == 1:
#     p = p +1
# elif M5 == 2:
#     x = x +1
# elif M5 == 3:
#     n = n+1
# else:
#     print("Voto não consta na lista")
#
# if p > x and p > n:
#     print(f"Playstation ganhou com {p} votos")
# elif x > p and x > n:
#     print(f"Xbox ganhou com {x} votos")
# else :
#     print(f"Nintendo ganhou com {n} votos")
#
#
# ********************************************************

#TIpos de assinatura

assinatura = input("Digite seu tipo de assinatura: ")
faturamento = float(input("Digite seu faturamento anual: "))

if assinatura == "Basic":
    bonus = faturamento * 0.70
    print(f"O valor bônus a ser pago é de {bonus}")
elif assinatura == "Silver":
    bonus = faturamento * 0.80
    print(f"O valor bônus a ser pago é de {bonus}")
elif assinatura == "Gold":
    bonus = faturamento * 0.90
    print(f"O valor bônus a ser pago é de {bonus}")
elif assinatura == "Platinum":
    bonus = faturamento * 0.95
    print(f"O valor bônus a ser pago é de {bonus}")
else:
    print("****ERRO****")