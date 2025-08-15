# [PYIA-A04] Crie uma função chamada media que receberá três números como argumentos. 
# Esta função deve calcular a média aritmética desses três números. 
# Para fazer isso, some os três números e, em seguida, divida o resultado por três. 
# Por fim, a função deve retornar o valor da média aritmética calculada.

# Função para calcular a média das notas de um aluno

numeros=[]

for i in range(3):
    numero =float(input(f"Digite o {i+1}º número: "))
    numeros.append(numero)

def media(numeros):
    return sum(numeros) / len(numeros)

resultado = media(numeros)
print(f"A média é: {resultado:.2f}")
        