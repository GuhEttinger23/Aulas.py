
# lista = []


# def padronizar_nomes_lista(nomes: list):
#     for nomes in nomes:
#      lista.append(nomes.title())


# padronizar_nomes_lista()


# def saudacao(nome: str) -> str:
#    return f"Ola {nome}"
# saudacao("Gustavo")


#TESTE DA REVISAO1


# def numero(num: int) -> int:
#     return num ** 2


# num = int(input("Digite o numero:  "))
# print(numero(num))


#TESTE DA REVISAO2


# nota1 = int(input("Digite sua primeira nota:  "))
# nota2 = int(input("Digite sua segunda nota:  "))
# nota3 = int(input("Digite sua terceira nota:  "))


# def calculo(nota1: int, nota2: int, nota3: int):
#     media = (nota1 + nota2 + nota3)  / 3
#     return f"{media:.2f}"


# print(calculo(nota1,nota2, nota3))


## *ARGS (Nao vai ter limite) ele trabalhar com tuplas
## a padronizacao vai ser pelo * pode ser qualquer nome de elemento


# def calcular_medoa(*args):
#     media = sum(args) / len(args)
#     return media
# print(calcular_medoa(1,3,5,3))


# def calcular_media(*num):
#     media = sum(num) / len(num)
#     return media
# print(calcular_media(1,3,5,3))


## KWARGS (permite de vc por informaçoes especificas), (transformar em um dicionario)
# def teste_kwargs(**kwargs):
#     return kwargs


# print(teste_kwargs(nome = "gustavo", idade = 16, trabalho = "dados"))




# def concatenar_strings(*args):
#    lista = ""
#    for i in args:
#       lista += i  
#    return lista


# print(concatenar_strings("O ", "dia ","esta ", "lindo."))




    # variavel["nome"] = "gustavo"
    # variavel["idade"] = 16
    # variavel["endereço"] = "rua joaquim"
    # return variavel


# texto = ("olá", "mundo", "belo")
# for i in texto:
#     print(i)




# quardado = lambda x: x ** 2
# maisculo = lambda nome: nome.upper()


# print(quardado(2))
# print(maisculo("felipe"))


