"""
Calculo do primeiro dígito do CPF
CPF: 746.824.890-70
Colete a soma dos 9 primeiros dígitos do CPF
multiplicando cada um dos valores por uma
contagem regressiva começando de 10

Ex.:  746.824.890-70 (746824890)
   10  9  8  7  6  5  4  3  2
*  7   4  6  8  2  4  8  9  0
   70  36 48 56 12 20 32 27 0

Somar todos os resultados: 
70+36+48+56+12+20+32+27+0 = 301
Multiplicar o resultado anterior por 10
301 * 10 = 3010
Obter o resto da divisão da conta anterior por 11
3010 % 11 = 7
Se o resultado anterior for maior que 9:
    resultado é 0
contrário disso:
    resultado é o valor da conta

O primeiro dígito do CPF é 7
"""
# 746.824.890-70

'''cpf = '891607050'
multiplicador = 10
res_multiplicacao = []
soma = 0
resultado = 0
cpf_atualizado = 0 # variavel que recebe o resultado com 2 digito validado
p_digito = 0
s_digito = 0
'''

'''
for i in cpf:
    res_multiplicacao.append(multiplicador * int(i))
    multiplicador -= 1
    soma = sum(res_multiplicacao)
    resultado = (soma * 10) % 11
    if resultado > 9:
        p_digito = 0
    else:
        p_digito = resultado
        cpf_atualizado = cpf + str(p_digito)
'''
cpf = '89160705035'
cpf_s_d = '891607050'
novo_cpf = ''
soma = 0
digito_1 = 0
digito_2 =0
cont = 10
multiplicador = 0

for i in cpf_s_d:
    multiplicador = cont * int(i)
    cont -= 1
    soma += multiplicador
digito_1 = (soma*10) % 11
if digito_1 > 9:
    digito_1 = 0


cont = 11
novo_cpf = cpf_s_d + str(digito_1)
soma = 0
multiplicador = 0

for i in novo_cpf:
    multiplicador = cont * int(i)
    cont -= 1
    soma += multiplicador
digito_2 = (soma*10) % 11
if digito_2 > 9:
    digito_2 = 0
novo_cpf = novo_cpf + str(digito_2)

if novo_cpf == cpf:
    print(f'O cpf: {cpf} é valido!')
else:
    print('O cpf digitado é invalido')

print(digito_1)
print(digito_2)
print(novo_cpf)



