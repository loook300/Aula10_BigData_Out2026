def calcula_bonus(v,s) :
    b = v *0.10
    s = s + b
    return b,s


#Inicia codigo
META = 12000

venda = float (input('Informe a venda do vendedor: '))
salario = float (input('Informe o Salario: '))


if venda >= META :
    #chama a função p/ bonus de 10%
    calcula_bonus(venda,salario)
    bonus,novo_salario =calcula_bonus (venda,salario)

    print(f'\n Valor do Bonus R$ {bonus}')
    print(f' Salario com bônus R$ {novo_salario}')

else:
    print('Sem Bônus')
    print(f'Salario: R${salario}')



