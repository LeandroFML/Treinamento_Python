# resposta = ""
# tentativas = 0
# while resposta != "42":
#     resposta = input("Qual a resposta da vida do universo e tudo mais\n")
#     tentativas = tentativas + 1
# print(f"Parabéns!\nVocê acertou!\nNão esqueça a sua toalha!\nNúmero de tentavias: {tentativas}")

# for variavel in range(500, 1000, 100):
#     print(variavel)

# for dia in ["segunda", "terça", "quarta", "quinta", "sexta"]:
#     if dia == "segunda" or dia == "quarta" or dia=="sexta":
#         print(dia)
#         print("É dia de colocar o lixo para fora!")

# opcao = 0
#
# while opcao != 4:
#     print("1 - Roda funcionalidade 1")
#     print("2 - Roda funcionalidade 2")
#     print("3 - Roda funcionalidade 3")
#     print("4 - Sair do Sistema ")
#
#     opcao = int(input("Informe a opcao desejada: "))
#
#     if opcao == 1:
#         print("Executando funcionalidade 1")
#     elif opcao == 2:
#         print("Executando funcionalidade 2")
#     elif opcao == 3:
#         print("Executando funcionalidade 3")
#     elif  opcao == 4:
#         print("Saindo do sistema...")
#     else:
#         print("Saindo do sistema ")

#********************************************************************************8
# Contador de calorias:
#
# contador = 1
# total_calorias = 0
#
# total_alimentos = int(input("Quantos alimentos você consumiu hoje: "))
#
# while contador <= total_alimentos:
#     receber = float(input(f"Digite o numero de calorias do alimento {contador}: "))
#     contador = contador +1
#     total_calorias = total_calorias + receber
# print(f"Quantidade de calorias ingeridas: {total_calorias}")

#*******************************************************************************************


 # Contador de transações:

# contador = 1
# # total_gasto = 0
# #
# # total_transacoes = int(input("Quantas transações você realizou hoje: "))
# #
# # while contador <= total_transacoes:
# #     receber = float(input(f"Digite o numero de calorias do alimento {contador}: "))
# #     contador = contador +1
# #     total_gasto = total_gasto + receber
# # print(f"Quantidade de dinheiro gasto: {total_gasto}")
# # print(f"Média de valor por transação: {total_gasto / total_transacoes}")

#***************************************************************************************8

# Jogo de Fibonacci

#
# variavel1= 0
# variavel2 = 1
# variavel3 = 0
#
# numero = int(input("Digite um número inteiro: "))
#
# while variavel1 < 150:
#     if numero == variavel1:
#         achei = True;
#
#     print(variavel1)
#     variavel3 = variavel1
#     variavel1 = variavel2
#     variavel2 = variavel3 + variavel2
#
#
# if achei :
#     print("Bem sucedida")
# else:
#     print("Mal sucedida")

# **********************************************************************
#
# Descobrindo a senha
#
# minutos = int(input("Insira os minutos da tela: "))
#
# f = 1
#
# for i in range(1, minutos + 1):
#     f *= i
# print(f)
#
# print(f"Senha necessária: LIBERDADE{f}")
