import configparser
import os

config = configparser.ConfigParser()
config_file = "C:\\Users\\leand\\Desktop\\arquivos\\kong.ini"

if not os.path.exists(config_file)
    raise FileNotFoundError(f"O arquivo não existe")
#LÊ o arquivo de configuração
config.read(config_file)
#exibindo o c tipo do objeto config
print(type(config))
#ACESSANDO AS INFOS
print(config)
print(config["general"],["app_name"])
#exibir todas as configurações
for secao in config.sections():
    print(secao)
    for chave, valor in config.items(secao):
        print(f"{chave} - {valor}")