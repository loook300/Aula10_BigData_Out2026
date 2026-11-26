def dobro(x):
    r = x *2 
    return r


def triplo(x):
    r = x *3 
    return r

def quadrado(x):
    r = x * x
    return r

num = float(input ('Informe um numero: '))

print("""
    [2] - Dobro
    [3] - Triplo
    [4] - QuaDrado

""")

opcao = int (input('Informe a opção: '))


match opcao:
        case 2 :
            resultado = dobro (num)
            print (f'\nO dobro é {resultado}')

        case 3 :
            resultado = triplo (num)
            print (f'O tripulo é {resultado}')

        case 4 : 
            resultado = quadrado (num)
            print (f'O quadrado é {resultado}')

        case _ :
            print('Opão Invalida')


