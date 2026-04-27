class PuestoTrabajo:
    def __init__(self, codigo=0, descripcion="",areaSolicitante="", plazasRequeridas=0,sueldo=0.0):
        self.codigo = codigo
        self.descripcion = descripcion
        self.areaSolicitante = areaSolicitante
        self.plazasRequeridas = plazasRequeridas
        self.sueldo = sueldo
    
    def __str__(self):
        return f"[{self.codigo}] {self.descripcion} ({self.areaSolicitante}) - {self.plazasRequeridas} plazas - S/{self.sueldo}"

    def __repr__(self):
        return self.__str__()

def buscaPuestoRepetido(lst, p_nuevo):
    for p in lst:
        if p.codigo == p_nuevo.codigo or p.descripcion == p_nuevo.descripcion or p.areaSolicitante == p_nuevo.areaSolicitante:
            return True
    return False

def ordBurbujaCodigoDesc(lst):
    n = len(lst)
    for i in range(n):
        for j in range(0, n - i - 1):
            if lst[j].codigo < lst[j + 1].codigo:
                lst[j], lst[j + 1] = lst[j + 1], lst[j]

def ordInsercionSueldoDesc(lst):
    n = len(lst)
    for i in range(1, n):
        valor_actual = lst[i]
        j = i - 1
        while j >= 0 and lst[j].sueldo < valor_actual.sueldo:
            lst[j + 1] = lst[j]
            j -= 1
        lst[j + 1] = valor_actual

def ordSeleccionTotalDesc(lst):
    n = len(lst)
    for mano in range(n - 1):
        posMayor = mano
        for ver in range(mano + 1, n):
            total_ver = lst[ver].plazasRequeridas * lst[ver].sueldo
            total_mayor = lst[posMayor].plazasRequeridas * lst[posMayor].sueldo
            if total_ver > total_mayor:
                posMayor = ver
        lst[mano], lst[posMayor] = lst[posMayor], lst[mano]

lista=[]
lista.append(PuestoTrabajo(101, "Programador", "Sistemas", 3, 3500.0))
lista.append(PuestoTrabajo(102, "Analista", "Finanzas", 2, 4000.0))
lista.append(PuestoTrabajo(103, "Vendedor", "Ventas", 5, 1500.0))
lista.append(PuestoTrabajo(104, "Soporte", "Sistemas", 4, 2000.0))
lista.append(PuestoTrabajo(105, "Gerente", "Gerencia", 1, 8000.0))
lista.append(PuestoTrabajo(106, "Asistente", "RRHH", 2, 1800.0))

while True:
    opc = int(input("1-Agrega, 2-MostrarTodo, 3-BorraPuesto, 4-BuscaSueldo, 5-PuestosAContratar, 6-Salir: "))
    if opc == 1:
        codigo = int(input("Ingrese código: "))
        descripcion = input("Ingrese descripción: ")
        area = input("Ingrese área solicitante: ")
        plazas = int(input("Ingrese plazas requeridas: "))
        sueldo = float(input("Ingrese sueldo: "))
        if len(descripcion) >= 3 and len(area) >= 3 and codigo > 0 and plazas > 0 and sueldo > 0:
            nuevo = PuestoTrabajo(codigo, descripcion, area, plazas, sueldo)
            
            if not buscaPuestoRepetido(lista, nuevo):
                lista.append(nuevo)
                print("Puesto agregado correctamente.")
            else:
                print("Error: Ya existe un puesto con ese código, descripción o área.")
        else:
            print("Error: Textos deben tener al menos 3 letras y números ser mayores a cero.")

    elif opc == 2:
        for p in lista:
            print(p)   

    elif opc == 3:
        ordBurbujaCodigoDesc(lista)
        elicodigo=int(input("Ingrese código a eliminar:"))
        for idx, q in enumerate(lista):
            if q.codigo == elicodigo:
                del lista[idx]
                print("Puesto eliminado.")
                break
            
    elif opc == 4:
        ordInsercionSueldoDesc(lista)
        buscasueldo = float(input("Ingrese sueldo a buscar: "))
        izq = 0
        der = len(lista) - 1
        encontrado = False
        while izq <= der:
            medio = (izq + der) // 2
            if lista[medio].sueldo == buscasueldo:
                i = medio
                while i >= 0 and lista[i].sueldo == buscasueldo:
                    print(lista[i])
                    i -= 1
                i = medio + 1
                while i < len(lista) and lista[i].sueldo == buscasueldo:
                    print(lista[i])
                    i += 1
                encontrado = True
                break

            elif lista[medio].sueldo < buscasueldo: 
                der = medio - 1
            else:
                izq = medio + 1

        if not encontrado:
            print("No hay puestos con ese sueldo.")

    elif opc == 5:
        ordSeleccionTotalDesc(lista)
        presupuesto = float(input("¿Cuánto dinero en total se invertirá en salarios?: "))

        gasto_total = 0
        print("--- Puestos que se cubrirán ---")
        for p in lista:
            total_puesto = p.plazasRequeridas * p.sueldo
            if gasto_total + total_puesto <= presupuesto:
                print(f"{p.descripcion} ({p.plazasRequeridas} plazas) - Total necesario: S/{total_puesto}")
                gasto_total += total_puesto
                
        print(f"Total invertido: S/{gasto_total}")

    elif opc == 6:
        print("Saliendo del programa...")
        break