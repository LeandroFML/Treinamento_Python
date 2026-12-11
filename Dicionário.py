# produto = {
#     "nomw": "Cafeteira",
#     "preço": 100.00,
#     "Fornecedores": ["Fornecedor Supimpa", "Fornecedor Legal", "Fornecedor Bacana"]
# }
from collections.abc import dict_itemiterator

#*******************************************
# dicionario = {
#     "Yoda": "Mestre Jedi",
#     "Obi-Wan": "Mestre Jedi",
#     'Anakin': "Cavaleiro Jedi",
#     "Grogu" : "Youngling",
#     "RD-D2": "Droid",
#     "Dex": "Balconista"
# }
#
# # print(dicionario["Andre"])
# print(dicionario.get("André"))
#
# print(dicionario.keys())
#
# for chave in dicionario.keys():
#     print(dicionario[chave])
#
# print(len(dicionario.values()))
# print("Mestre Jedi" in dicionario.values())
#
# print(dicionario.items())
#
# for item in dicionario.items():
#     nome, categoria = item
#     print(f"O personagem {nome} é um {categoria}")
#************************************************************************

# Dicionario = {}
#
# Dicionario["Andre David"] = "Professor"
#
# print(Dicionario)
#
# Dicionario.update({"Juqinha": "Professor"})
# print(Dicionario)
#
# funcionarios = {}

# while input("Quer inserir um funcionário? S-Sim, N-Não").upper() !="N":
#     nome = input("Informe o nome do funcionário: ")
#     funcao = input("Informe a função do funcionário: ")
#     funcionarios.update(({nome:funcao}))
#
# print(funcionarios)

#**************************************************************************************

# dicionario = {
#     "Yoda": "Mestre Jedi",
#     "Obi-Wan": "Mestre Jedi",
#     'Anakin': "Cavaleiro Jedi",
#     "Grogu" : "Youngling",
#     "RD-D2": "Droid",
#     "Dex": "Balconista"
#
# }
#
# print(dicionario)
#
# dicionario.pop("Yoda") #Exclui a chave junto com seu valor
# print(dicionario)
#
# dicionario.popitem() #Exclui o ultimo item do dicionário
# print(dicionario)
#
# dicionario.clear() #Exclui todo dicionário
# print(dicionario)

#**************************************************************

contatos = {
    "Clark Kent":
        {
            "Celular":"123456",
            "Email": "super@krypton.com"
        },
    "Bruce Wayne":
        {
            "Celular": "654321",
            "Email": "bat@caverna.com.br"
        }
}

for nome, formas_contato in contatos.items():
    print({f"{nome}"})
    for tipo, contato in formas_contato.items():
        print(f"{tipo} - {contato}")


