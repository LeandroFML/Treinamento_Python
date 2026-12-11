def velocidade_media(distancia, tempo):

    vm = distancia / tempo
    return vm


print(f"A velocidade média foi de  {velocidade_media(500, 3)}")

velocidades_medias = []
for dia in ["Segunda", "Terça", "Quarta", "Quinta", "sexta"]:
    dist = float(input(f"Insira a distancia percorrida na {dia}"))
    temp = float(input(f"Insira o tempo da viagem da `{dia}"))
    velocidades_medias.append(velocidade_media(dist, temp))

print(f"As velocidades médias da semana foram {velocidades_medias}")