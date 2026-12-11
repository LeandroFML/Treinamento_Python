#criando variavel de texto
conteudo = "Há muito tempo atrás, em uma galáxia muito, muito distante"

#usadno a função open para criar um objeto do tipo de arquivo
# arquivo = open("c:\\Users\\leand\\Desktop\\arquivos\\arquivo.txt", "w", encoding="UTF-8")

#escrevdno conteudo la dentro
# arquivo.write(conteudo)

#Escrevendo conteúdo da variável conteudo dentr do arquivo em modo a
arquivo = open("C:\\Users\\leand\\Desktop\\arquivos\\arquivo.txt", "a", encoding="UTF-8")
arquivo.write("\nTeste novo")

#fechando arquivo
arquivo.close()