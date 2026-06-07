# Media para notas escolares

notas = [10, 8, 7, 6, 5]
media_notas = sum(notas) / len(notas)
print(f" a média das suas notas é: {media_notas}") 
if media_notas >= 5:
    print(" você está aprovado")
else:
    print(" você está reprovado")

# conversão de moedas

moeda = input("Qual moeda você deseja converter, euro ou dolar?")
if moeda  == "dolar":
    valor = input("quantos dolares será convertido?")
elif moeda == "euro":
    valor = input("quantos euros sera convertido?")

try:
    valor= float(valor)
    cotacao_dolar = 5.25  
    cotação_euro = 5.97
    valor_em_reais = valor * cotacao_dolar
    valor_em_euro = valor* cotação_euro  
    
    if moeda == "dolar":
        print(f"O valor em reais é: R$ {valor_em_reais:.2f}")
    elif moeda == "euro":
         print(f"O valor do euro convertido é:R${valor_em_euro:.2f}")
    
except ValueError: # Se a conversão falhar, captura a exceção ValueError
    print("Valor inválido. Por favor, insira um número válido.") # Imprime uma mensagem de erro informando que o valor é inválido

###############################################################################################################################

moeda = input("Qual moeda você deseja converter, euro ou dolar?")
valor = input("quanto converter?")
valor = float(valor)
def conversao (moeda,valor):
    if moeda == "dolar":
        valor_em_reais = valor * 5.25
    elif moeda == "euro":
        valor_em_reais = valor * 5.95
    return valor_em_reais
resultado = conversao(moeda,valor)
print(f"o valor em reais é: R${resultado:.2f}")
continuar = input("Você quer continuar? sim ou não?")
while continuar == "sim":
    moeda =input("Qual moeda você deseja converter, euro ou dolar?")
    valor = input("quanto converter?")
    valor = float(valor)
    resultado = conversao(moeda,valor)
    print(f"o valor em reais é: R${resultado:.2f}")
    continuar = input("Você quer continuar?Sim ou não?")
    
    
