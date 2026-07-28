from time import sleep

print('=*' * 15)
print('<<<<' + ' CADASTRO DE PRODUTOS ' + '>>>>')
print('=*' * 15)

quantidade = int(input('DIGITE A QUANTIDADE DE PRODUTOS A SEREM CADASTRADOS: '))
soma = 0
produtos_acima_100 = 0
produtos_abaixo_50 = 0

for c in range(1, quantidade + 1):
    print('{}º PRODUTO:'.format(c))
    nome = str(input('NOME: ')).strip()
    preco = float(input('PREÇO: '))
    soma += preco
    if c == 1:
        maior_preco = preco
        menor_preco = preco
        produto_mais_caro = nome
        produto_mais_barato = nome
    else:
        if preco > maior_preco:
            maior_preco = preco
            produto_mais_caro = nome
        if preco < menor_preco:
            menor_preco = preco
            produto_mais_barato = nome
    if preco > 100:
        produtos_acima_100 += 1
    if preco < 50:
        produtos_abaixo_50 += 1
diferenca = maior_preco - menor_preco
media = soma / quantidade

print('=*' * 21)
print('<<<< ANALISANDO PRODUTOS CADASTRADOS >>>>')
print('=*' * 21)
sleep(2)
print('\nForam cadastrados {} produtos\n'.format(quantidade))
print(f'Produto mais caro: {produto_mais_caro} - R$ {maior_preco:.2f}')
print(f'Produto mais barato: {produto_mais_barato} - R$ {menor_preco:.2f}')
print(f'Preço médio: R${media:.2f}')
print(f'Produtos acima de R$100,00: {produtos_acima_100}')
print(f'Produtos abaixo de R$50,00: {produtos_abaixo_50}')
print(f'A diferença do produto mais caro para o mais barato é de R${diferenca:.2f}')