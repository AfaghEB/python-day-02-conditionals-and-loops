precio = float(input("precio:" ))
if precio is None:
    print("Registro nulo")
    #None en python significa valor nulo/vacio (sin dato)
elif precio < 0:
    print("precio invalido")
elif precio == 0:
    print("Precio cero")
else:
    print(f"precio valido\nPrecio: {precio:.2f}")
    #\n para ir a siguiente linea

precios = [10.0, -5.0, 25.5, 0.0, 120.0]
for precio in precios:
    print(f"Revisando precio: {precio:.2f}")

precios_validos = [] #para que empieza de [] y que nos crea una lista nueva
for precio in precios:
    if precio > 0:
        precios_validos.append(precio) #para meter los datos recogidos en la lista
print(precios_validos)

facturas = [50.0, 120.0, -10.0, 200.0, 0.0]
total = 0  #para que la operacion empieza de cero
for factura in facturas:
    if factura > 0:
     total += factura 
print (f"total: {total:.2f}")

numeros = [10.0, 25.0, -5.0, 80.0]
i = 0
while i < len(numeros):
 if numeros[i] < 0:
   print("valor nrgativo!")
   break
 print(f"precio ok: {numeros[i]}")
 i += 1 #para avanzar a siguienta posicion sino se repitira la primera posicion

pedidos = [15.0, 120.0, 450,0 -5.0]
pedido = 0
for pedido in pedidos:
   if pedido < 0:
      print("pedido invalido")
   elif pedido < 100 :
      print("pedido pequeno")
   else:
      print("pedido grando") 
