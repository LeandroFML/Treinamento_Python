#importando o módulo json
import _json

import json

#dicionário para usar como exemplo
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

#convertendo o dicionário para uma string o formato json
conteudo_string = (json.dumps(contatos, indent=4, ensure_ascii=False))
#criando arquivo
arquivo = open("C:\\Users\\leand\\Desktop\\arquivos\\agenda.json", "w", encoding="UTF-8")
#escrevendo o JSON dentro do arquivo
arquivo.write(conteudo_string)
#fechando
arquivo.close()
