# rm = (input("Insira seu RM: "))
# idade = int(input("Insira sua idade: "))
#
#
# if idade >= 18:
#     print(f"Seu cadastro foi realizado, aluno de RM{rm}")
#     print("Os detalhes serão enviados para o seu email")
#
# else:
#     autorizacao = input("Você tem autorização dos seus pais? ")
#     if autorizacao == "S":
#         print("Sua participação foi autorizada!")
#         print("O email será enviado aos seus pais.")
#     else:
#         print("****ERRO****: Você é menor de idade")
#
# print("O programa será finalizado! ")

# ************************

# pontuacao = int(input("Por favor informe a pontuação: "))
#
# if pontuacao >=1000:
#     print("Você recebeu 3gb de bônus")
# elif pontuacao >= 500:
#     print("Você recebeu 1,5gb de bônus")
# elif pontuacao >=200:
#     print("Você recebeu 500mb de bônus")
# else:
#     print("Você não tem bônus")

# *********************************

# username = input("Digite seu nome de usuário: ")
# senha = input("Digite a sua senha de usuário: ")
#
# if username.lower == "darth_vader" and senha == 1138:
#     print("login bem sucedido")
# else:
#     print("login não autorizado!")

valor_compra = float(input("Por favot, informe o valor da compra: "))
cupom = input("Digite um cupom válido: ")

if valor_compra >= 1000 or cupom == "FESTA":
    valor_compra = valor_compra * 0.9
else:
    print("Sem desconto")
print(f"A sua compra teve o valor de R${valor_compra}")