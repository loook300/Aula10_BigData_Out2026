def calcule_multa(p):
    b = p  * MULTA

    return b



LIMITE = 100 
MULTA = 4

#acada 100 quilos multa de 4,00 por quilo excedente 
peixe = float (input('Infome o peso Total de peixes: '))

if peixe >= LIMITE :
    execedente = peixe - LIMITE
    multa_cal = calcule_multa(execedente)
    print(f'Valor da multa: R${multa_cal}')

else:
    print('Sem Multa')   
