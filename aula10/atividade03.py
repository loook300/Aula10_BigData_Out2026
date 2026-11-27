import random              # Numeros aleatorios 
import subprocess          #Processos 

def soma (x,y):
    b = x + y
    return b

def sub (x,y):
    b = x - y
    return b

def mult (x,y):
    b = x * y
    return b

def div (x,y):
    b = x / y
    return b





#num1 = float (input('Informe um numero '))
#num2 = float (input('Informe o segundo numero '))

subprocess.run('cls',shell=True)

num1 =random.randint(10,100)
num2 =random.randint(1,10)
print(f'\nNúmero {num1} e Número {num2}')

print("""
        [1] - soma
        [2] - Subtração
        [3] - Multiplicação
        [4] - Divisão

    """)
opcao = int (input('Informe a opção: '))

match opcao:
    case 1 :
                    resultado = soma (num1,num2)
                    print (f'\nA Soma é {resultado}')
    case 2 :
                    resultado = sub (num1,num2)
                    print (f'\nA Subtração é {resultado}')

    case 3 :
                    resultado = mult (num1,num2)
                    print (f'A Multiplicação é {resultado}')

    case 4 : 
                    resultado = div (num1,num2)
                    print (f'A Divisão é {resultado}')

    case _ :
                    print('Opão Invalida')



