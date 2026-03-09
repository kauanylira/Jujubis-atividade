numero= input ('digite um numero:')
numero= int(numero)
validapositivo = numero>0
validanegativo = numero<0
if validapositivo:
    print("o numero e positivo")
elif validanegativo:
    print("o numeroe negativo")
else:
    print("o numero e zero")
