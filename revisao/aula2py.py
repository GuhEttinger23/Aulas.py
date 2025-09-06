# lista = []
# tupla = ()


# conjuto = set()


# conjunto = {"Gustavo", 1.71, 16}


# conjunto2 = {"felipe", "cleber", "luiza", "gustavo"}


# conjunto3 = conjunto.intersection(conjunto2)


# conjunto4 = conjunto.union(conjunto2)




# print(conjunto2)




# lista = ["felipe", "cleber", "luiza", "gustavo", " joao", "luis", "adolfo" ]
         
# lista = set(lista)
# print(lista)


# conjunto = ["felipe", "cleber", "luiza", "gustavo", " joao", "luis", "adolfo" ]


# conjunto2 = ["geovanna", "camila", "emily", "duda"]


# conjunto.update(conjunto2)


# print(conjunto)


#EXERCICIO1


# conjunto = set()


# conjunto.add("maçã")
# conjunto.add("banana")
# conjunto.add("uva")
# conjunto.add("laranja")
# print(conjunto)


# for i in range(5):
#     fruta = input("Digite uma fruta: ")
#     conjunto.add(fruta)
#     print(conjunto)




#EXERCICIO2


# lista1 = [ "ovos", 'banana', 'arroz' , "feijao", "batata" ]
# lista2 = ["arroz", "carne", "biscoito", "refri", "batata"]


# conjunto1 = set(lista1)
# conjunto2 = set(lista2)
# print(conjunto1 | conjunto2)


# EXEMPLO DO DIA A Dia
# lista_acessos = {"robson@g","thalita@", "emily@g","talles@g", "douglas@g", "fernanda@g"}
# lista_cli = { "douglas@g", "fernanda@g"}
 
# lista_acessos = set(lista_acessos)
# lista_cli = set(lista_cli)


# lista_enviarmsg = lista_acessos- lista_cli
# print(lista_enviarmsg)


# diconario = {
# "nome": "gustavo",
# "estado civi": "solteiro",
# "idade": 16,
# "nacionalidade": "brasileiro",
# "notas":(9, 1 , 7 , 8)
# }
# print(diconario)


# social_name = input("digite seu nome: ")
# username = input("digite o seu nome de usuario: ")


# usuarios = {
#    1:{
#        "username": username ,
#        "social_name": social_name
#    },


#    2 :{
#        "username": "felipeett" ,
#        "social_name": "felipe rezende"
#    },


#    3: {
#         "username": "douglaszk" ,
#        "social_name": "douglas zaire"


#    }
# }
# print(usuarios[1])


# social_name = input("digite seu nome: ")
# username = input("digite o seu nome de usuario: ")


#
   
# }  
# for chave , valor in usuarios.items():
#     print(chave, valor)


# usuarios = {
   
#        "username": "gustavo" ,
#        "social_name": "gusta_ett",
#        "city":"brasil"
# }
# bairo = {"bairro" : "vila norma"}


# usuarios.update(bairo)
# print(usuarios)


#EXERCICIO 9


# dicinario = {}


# nome = input("Digite seu nome: ")  
# idade = int(input("Digite sua idade: "))
# cidade = input("Digite sua cidade: ")  
# est_civil =input("Digite seu estado civil: ")


# dicinario["nome"] = nome
# dicinario["idade"] = idade
# dicinario["cidade"] = cidade
# dicinario["est_civil"] = est_civil


# for chave, valor in dicinario.items():
#     print(f"{chave}: {valor}")

