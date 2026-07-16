#diccionarios
Productos={
    'M001': ['alimento premium', 'COMIDA', 'dogplus', 10,True,False],
    'M002': ['arena aglomerante', 'HIGIENE', 'catclean', 8,True,False],
    'M003': ['snakc dental', 'SNACK', 'bitejoy', 1,True,False],
    'M004': ['shampoo suave', 'HIGIENE', 'petcare', 0.5,True,False],
    'M005': ['correa nylon', 'ACCESORIOS', 'walkpro', 0.3,True,False],
    'M006': ['cama mediana', 'ACCESORIOS', 'cozypet', 2,True,False]
    }
stock={
    'M001': [32990,12],
    'M002': [9990,0],
    'M003': [5490,25],
    'M004': [7990,5],
    'M005': [11990,7],
    'M006': [24990,3],
    }

#menú
def leer_opcion():
    print ("==========MENÚ PRINCIPAL==========")
    print ("1. Unidades por categoría")
    print ("2. Búsqueda de producto por rango de precio")
    print ("3. Actualizar precio de producto")
    print ("4. Agregar producto")
    print ("5. Eliminar producto")
    print ("6. Salir")
    print ("==================================")
    opc= int (input(" ingrese su opción (1-6): "))
    validarOpcion (leer_opcion, opc)
    return opc
def validarOpcion (leer_opcion, opc):
    if opc<1 or opc>6:
        print ("opcion invalida, numeros enteros entre 1 y 6")
        opc= int (input(" ingrese su opción (1-6): "))
#opc1
def unidades_categoria (Productos, stock):
    contador=0
    buscarCategoria= input ("ingrese la categoría a buscar: ").upper()
    for i in Productos:
      if buscarCategoria==Productos[i][1]:
          codigoProducto=i
          stockProducto= stock[i][1]
          contador= contador+ stockProducto
    if contador!=0:
        print (f"hay un total de {contador} productos de {buscarCategoria}")
    else:
        print (f"no hay productos de {buscarCategoria}")
#opc2
def busqueda_precio (Productos, stock):
    p_min = int (input("ingrese el precio mínimo de busqueda: $"))
    p_max = int (input("ingrese el precio máximo de busqueda: $"))
    encontrado=False
    for i in stock:
        if i == stock[i][0]:
            precioProducto= stock[i][0]
            if precioProducto>=p_min and precioProducto<=p_max:
                encontrado=True
                print (f"nombre:{Productos[i][1]}\t | \t Codigo: {stock[i]}")
    if encontrado==False:
        print (f"no existe ningun producto entre ${p_min} y ${p_max}")
#op3
def buscar_codigo (Productos):
    buscarCodigo= input ("ingrese el codigo a buscar: ") .upper ()
    for i in Productos:
        if buscarCodigo == Productos[i]
            print (f"{producto[i] -- Producto[i][0]")
            codigo= producto[i]
            return codigo
        else:
            print ("producto no existe")


def actualizar_precio (buscar_codigo, stock):
    buscar_codigo (Productos)
    codigo= stock[i]
    nuevoPrecio= int (input ("igrese el nuevo precio: $")
    stock[i][0]= nuevoPrecio
        while True:
            seguir= input ("desea seguir con otro producto? (S/N)") .upper ()
                if seguir == 'S':
                    buscar_codigo (Productos)
                    nuevoPrecio= int (input ("igrese el nuevo precio: $")
                    stock[i][0]= nuevoPrecio
                if seguir== 'N':
                    break
#opc4
def agregar_producto (Productos, stock):
    print ("AGREGAR PRODUCTO:"
        codigo= input ("ingrese el codigo nuevo: ") .upper () .sprit ()
        nombre= input ("ingrese el nombre: ") .upper () .sprit ()
        categoria= input("ingrese la categoria: ") .upper () .sprit ()
        marca= input("ingrese la narca: ") .upper () .sprit ()
        peso= float (input ("ingrese peso en kg: ")
    Produto[codigo] = ['nombre','categoria','marca','peso'] .append
        precio= int (input ("ingrese el precio por unidad: $")
        stock= int (input ("ingrese las unidades en stock: ")
    stock[codigo]= ['precio','stock'] .append
#opc5
def eliminar_producto(Productos,stock):
    

#opc6
def salir ()
    print ("program finalizado")
#principal
while True:
    leer_opcion()
    opc= leer_opcion()
    
    if opc==1:
        
        unidades_categoria (Productos, stock)
        
    elif opc==2:

        busqueda_precio (Productos, stock)
        
    elif opc==3:
        
        actualizar_precio (buscar_codigo, stock)
        
    elif opc==4:

        agregar_producto (Productos, stock)
        
    elif opc==5:
        
        eliminar_producto(Productos,stock)
        
    elif opc==6:
        salir ()
        break
