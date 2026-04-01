#--Ana Gabriely Teixeira da Silva--

print("Insira sua nota durante os 3 bimestres. Apenas numeros!")
bimestre1 = float(input("Insira sua nota do 1 bimestre: "))
bimestre2 = float(input("Insira sua nota do 2 bimestre: "))
bimestre3 = float(input("Insira sua nota do 3 bimestre: "))
bimestre4 = (bimestre1+bimestre2+bimestre3)/3
if bimestre4 >= 5 and bimestre4 <= 10:
    print(f"sua media foi {bimestre4}, voce passou! Mas busque melhorar.")
elif bimestre4 == 10:
    print("Parabens! Voce foi aprovado!")
elif not bimestre4 == float:
    print("insira um valor valido!")
else:
    print("Sinto muito! voce foi reprovado!")