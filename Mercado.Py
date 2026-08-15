#==== DESAFIO 012 ====
print ("==== MERCADO DA MANU ====")
print ("[1] Fone de ouvido R$15")
print ("[2] Teclado R$70")
print ("[3] Mouse R$20")
fone1 = "fone"
teclado1 = "teclado"
mouse1 = "mouse"
fone = 15
teclado = 70
mouse = 20
r1 = input("Você quer comprar algum produto?[sim/nao] ")
if r1 == "sim":
   p = int(input("Ok, qual produto você irá comprar? "))
   if p == 1:
      print (f"O valor do {fone1} é R${fone}")
      import pyfiglet
      print(pyfiglet.figlet_format("VOCÊ GANHOU UM DESCONTO DE 5%!"))
      f1 = fone - (fone * 0.05)
      print(f"Seu total ficou: R${f1}")
   elif p == 2:
      print (f"O valor do {teclado1} é R${teclado}")
      import pyfiglet
      print(pyfiglet.figlet_format("VOCÊ GANHOU UM DESCONTO DE 5%!"))
      f2 = teclado - (teclado * 0.05)
      print (f"Seu total ficou: R${f2}")
   elif p == 3:
      print (f"O valor do {mouse1} é R${mouse}")
      import pyfiglet
      print(pyfiglet.figlet_format("VOCÊ GANHOU UM DESCONTO DE 5%!"))
      f3 = mouse -(mouse * 0.05)
      print (f"Seu total ficou: R${f3}")
   else:
      print ("what irmom?")
else:
   print ("Ok então, até!")
#ManuzeteNérapazzz