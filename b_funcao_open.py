#usando a função open para criar um objeto do tipo arquivo
arquivo = open("C:\\Users\\leand\\Desktop\\arquivos\\arquivo.txt", "r", encoding="UTF-8")

#Verificando o tipo do objeto arquivo
print(type(arquivo))

#printando o objeto do arquivo
print(arquivo)

#printando o conteúdo do objeto do arquivo
print(arquivo.read())

#fechando o arquivo
arquivo.close()