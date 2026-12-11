# #Criação de uma lista vazia
# jedi = []
# #Criação de uma lista com os jedi Yoda, Luke, Obi-Wan, Anakin
# jedi = ["Yoda", "Luke", "Obi-Wan", "Anakin"]
#
# #Exibição de uma lista completa:
# print(jedi)
#
# #Exibição de uma posiçãi específica na lista
# print(jedi[1])
#
# #Exibição dos últimos elementos
# print(jedi[-1])
# print(jedi[1:2])
#
# #Exibição de cada item da lista
# for nome in jedi:
#     print(nome)

    # *************** Insercção de item na lista*******************

# jedi = ["Yoda", "Luke", "Obi-Wan", "Anakin"]
#
# print(f"A lista original contém: \n {jedi}")
#
# #Inserção no fim da losta
# jedi.append("Luminara")
# print(f"Após a inserção a lista contém: \n {jedi}")
#
# #Inserção no fim da lista com input
# jedi.append(input("Insira o nome de um jedi: "))
# print(f"Após a inserção a lista contém: \n {jedi}")
#
# #Imserção em posição
# jedi.insert(1, "CEBOLINHA")
# print(f"Após a inserção a lista contém: \n {jedi}")

# *************** Remoção de item na lista*******************

# jedi = ["Yoda", "Luke", "Obi-Wan", "Anakin"]
# print(jedi)
# #Remoção do último valor
#
# jedi.pop()
# print(jedi)
# #Remoção de um valor em posição específica
#
# jedi.pop(1)
# print(jedi)
#
# #Remoção de um item específico
#
# jedi.remove("Yoda")
# print(jedi)
#
# #Apagar a lista toda
# jedi.clear()
# print(jedi)

# *************** métodos de  lista*******************

# valores = [1, 7, 7, 19, 3, 2, 11, 15, 6, 1, 5, 3.5]
#
# #Exibição da lista
# print(f"A lista foi criada assim: {valores}")
#
# #contagem de elementos 1
# contagem = valores.count(1)
# print(f"Contagem de números 1: {contagem}")
#
# #Invertendo a lista
# valores.reverse()
# print(f"A lista invertida ficou assim: {valores}")
#
# #Ordenando a lista
# valores.sort()
# print(f"Ordem crescente {valores}")
# valores.sort(reverse=True)
# print(f"Ordem decrescente {valores}")
#
# #tamanho da lista
# quantidade = len(valores)
# print(f"A quantidade de elementos na lista é: {quantidade}")
#
# #Soma dos elementos
# soma = sum(valores)
# print(f"A soma dos valores é {soma}")

# *****************Lista para notas********************************
notas = []

while input("Deseja inserir uma nota? S - Sim, N - Não").upper() !="N":
    notas.append(float(input("Por favor, insira a nota: ")))

media_aritimetica = sum(notas) / len(notas)

print(f"Para as notas digitadas, a média foi de {media_aritimetica}")