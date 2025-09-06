# lista_nomes.append("João")
# print(lista_nomes[-1])
# for elemento in lista_nomes:
#     print(elemento)
# lista_nomes.pop()
# print(lista_nomes)
# print(lista_nomes.count("Pedro"))
# print(lista_nomes.index("Pedro"))
# lista_nomes.insert(2, "João")
# print(lista_nomes)
# lista_nomes.remove("Felipe")
# print(lista_nomes)
# lista_nomes.reverse()
# print(lista_nomes)
# lista_nomes.sort()
# print(lista_nomes)


# p# idade = 6
# nome = "Gustavo"
# lista_nomes = ["Gustavo", "Pedro", "Felipe", "Giovana"]
# lista = [True, "Francisco", 22, 1.75]
# tupla = (True, "Francisco", 22, 1.75)
# print(lista)
# print(tupla)


# print(tupla.count(22))
# print(tupla.index(True))


# print(type(lista_nomes))


# lista_nomes = ["Gustavo", "Felipe", "Davi", "Cleber", "Gian", 22, 34, 1.76, 1.56]
# print(lista_nomes [1])


# Suponha que você está gerenciando uma competição esportiva e tem
# uma lista de tuplas representando os resultados das equipes em
# diferentes modalidades. Cada tupla contém o nome da equipe, seguido
# por uma lista de pontuações obtidas em cada rodada da competição.


# 1.Calcule a média das pontuações de cada equipe e armazene esses
# valores em uma nova lista chamada medias.
# 2.Ordene a lista medias em ordem decrescente.
# 3.Crie uma nova lista chamada classificacao que contém tuplas, onde
# cada tupla contém o nome da equipe e sua média de pontuações.
# 4.Exiba na tela a classificação final das equipes, mostrando o nome da
# equipe e sua média, da equipe com a pontuação mais alta para a
# mais baixa.


# tupla1 = ("falcoes", [20, 25, 12],"dourados", [22, 18, 14])
# medias = []
# contador = 0
# for i in tupla1:
#     soma = 0
#     if contador % 2 !=0 :
#         for j in i:
#             soma +=j
#             print(soma)
#         divisao = soma/3
#         medias.append(divisao)
#     print("-"*20)
#     contador +=1
# print(medias)
# medias.sort()
# print(medias)
# classif = [("falcoes", medias[1]), ("dourados", medias[0])]
# print(classif)
