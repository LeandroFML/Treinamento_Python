#usando a função open para criar um objeto do tipo arquivo
arquivo = open("C:\\Users\\leand\\Desktop\\arquivos\\arquivo.txt", "r", encoding="UTF-8")

#printando o contéudo do objeto do arquivo
#print(arquivo.read())

#pritando uma linha do arquiv
# print(arquivo.readline())
#
# #pritando outra linha do arquiv
# print(arquivo.readline())

#passando conteúdo para uma lista
lista_linhas= arquivo.readlines()

#comprovando tipo do arquivo
print(type(lista_linhas))
print(lista_linhas)

#colocando em ordem alfabética
lista_linhas.sort()
print(lista_linhas)

# exibindo uma linha por vez, com for e o método readlines()
for linha in lista_linhas:
    print(linha)

#fechando o arquivo
arquivo.close()
