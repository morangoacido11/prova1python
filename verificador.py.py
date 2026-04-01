#--Ana Gabriely Teixeira da Silva-- 
usuario = input("Coloque seu nome de usuario ")
usuario_correto = 'admin'
if not usuario =='admin':
  print("Acesso limitado")
elif usuario == "":
    print("Caractere invalido!")
else: 
  print("Acesso liberado")
