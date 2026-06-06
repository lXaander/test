#1

ListaPersonas = []

MostrarMenu = True


while MostrarMenu == True:

    print("1) Agregar persona")
    print("2) Listar personas")
    print("3) Eliminar persona")
    print("4) Salir ")

    opcion = input("Ingrese la opcion que desea ejecutar: ")


    if opcion == '1':
        Agregar = input("Ingrese el nombre de la persona: ")
        if Agregar in ListaPersonas:
            print("No se puede agregar a la persona, ya que se encuentra registrada")
        else:

            ListaPersonas.append(Agregar)

            print("Persona agregada correctamente a la lista")    

    if opcion == '2':
        for i in ListaPersonas:
            print("Listado de personas Registradas: ")
            print(ListaPersonas)

    elif opcion == '3':

        Eliminar = input("Ingrese el nombre de la persona a elmininar:  ")
        ListaPersonas.remove(Eliminar)
        print("Persona eliminada correctamente ")

    elif opcion == '4':
        print("")
        MostrarMenu == False
    else:
        print("Ingrese una opcion valida")

#ahora cambio