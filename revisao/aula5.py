#ATIVIDADE 1
#for nota in range(10):
#    nota =
#    if nota < 0:
#        print('Esse numero e invalido, continue digitando')
#    elif nota > 10:
#        print('Esse numero e invalido, continue digitando')    
#    else:
#        print('Essa nota e valida')
#        break    




#ATIVIDADE 2
#for i in range(4):
 #   nome = input('Digite seu nome de usuario: ')
#    senha = input('Digite sua senha: ')
#    if nome == senha:
#        print('Usuario e senha sao iguais por favor digite novamente ')
#    else:
#        print('Usario e senha sao diferentes')
#        break        




#ATIVIDADE 3
#for i in range(5):
#    nome = input('Digite seu nome: ')
#    if len(nome) < 3:
#         print('Nome valido')


#    idade = int(input('Digite sua idade: '))
#    if not(0<  idade < 150):
#        print('Idade valida')


#    salario = float(input('Digite seu salario: '))
#    if salario <= 0:
#        print('salario ivalido')
#        continue


#    sexo = input('Digite seu sexo: ')
#    if sexo not in ('M', 'F'):
#        continue


#    estcivil = input('Digite seu estado civil s, c, v, d: ').lower()
#    if estcivil not in( 's', 'c', 'v', 'd'):
#        continue
#    break


#ATIVIDADE 4
paisA = 80000
paisB = 200000
contador = 0


while paisA <= paisB:
    paisA = paisA * (1 +  3/100)
    paisB = paisB * (1 + 1.5/100)
    contador +=1


print(f'Sera necessario {contador} anos para o Pais A passar ou igualar o Pais B')



