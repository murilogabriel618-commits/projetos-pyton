
continuar = "sim"
while continuar == "sim":
   salario = float(input("qual é o seu salario?"))
   aluguel = float(input("valor aluguel:"))
   agua = float(input("valor da conta de agua:"))
   energia = float(input("valor da conta de energia:"))
   carro = float(input("valor do carro:"))
   metas = float(input("valor para ser guardado:"))

   contas = {
    
    "aluguel": aluguel,
    "agua": agua,
    "energia": energia,
    "carro": carro
  }
   total_de_gastos = sum(contas.values())
   sobra = salario - total_de_gastos
   guardado = metas
   oque_sobrou = sobra - metas
   print(f"total de gastos:R${total_de_gastos}")
   print(f"Sobra do mês: R${sobra}")
   print(f"guardado: R${guardado}")
   print(f"Oque sobrou depois de tudo pago e dinheiro guardado: R${oque_sobrou}")
   if oque_sobrou > 0:
    print("você está com saldo positivo")
   else:
    print("você está com saldo negativo")
   continuar =input("você quer continuar? sim ou não?")
     