import json
import _json

#função open para criar objeto
arquivo = open("C:\\Users\\leand\\Desktop\\arquivos\\agenda.json", "r", encoding="UTF-8")
#coloadno conteudo em uma variável string
dicionario = json.loads(arquivo.read())

#fechando
arquivo.close()

print(dicionario)