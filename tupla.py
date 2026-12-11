# categorias  = ("A", "B", "C", "D", "E")
#
# print(categorias[0])
# print(len(categorias))
#
# categoria = input("Insira a categoria da sua CNH: ")
#
# if categoria in categorias:
#     print("Categoria existente")
# else:
#     print("Categoria inexistente")

inimigos = [(10, 5), (30,3), (1, 50)]
while len(inimigos) > 0:
        x = int(input('Informe um eixo para o x: '))
        y = int(input('Informe um eixo para o y: '))

        if (x, y) in inimigos:
            print("Você acertou um inimigo!")
            inimigos.remove((x, y))
        else:
            print("Você errou!")

        print(f"Agora restam {len(inimigos)} inimigos no mapa.")
