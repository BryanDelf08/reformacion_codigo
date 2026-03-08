from model.cuenta import BD

def menu():
    print("")
    print("===============================================")
    print("Sistema de cuentas (versión inicial del taller)")
    print("===============================================")
    print("1) Crear cuenta")
    print("2) Listar cuentas")
    print("3) Depositar")
    print("4) Retirar")
    print("5) Buscar por titular")
    print("0) Salir")
    print("")

def mostrar_cuenta_creada(cuenta):
    print(
        "Cuenta creada. ID:",
        cuenta["id"],
        "Titular:",
        cuenta["titular"],
        "Saldo:",
        cuenta["saldo"],
    )

def listar_cuentas():
        if len(BD) == 0:
            print("No hay cuentas registradas.")
            return
        print("Listado de cuentas")
        for k in BD:
            c = BD[k]
            print(" - ID:", c["id"], "Titular:", c["titular"], "Saldo:", c["saldo"])

def listar_cuentas_por_titular(encontrados):
        if len(encontrados) == 0:
            print("No se encontraron cuentas para ese titular.")
        else:
            print("Cuentas encontradas:")
            for c in encontrados:
                print(
                    " - ID:", c["id"], "Saldo:", c["saldo"], "Creada:", c["creada"]
                )

def pedir_datos_cuenta():
    titular = input("Titular: ").strip()
    saldo = input("Saldo inicial: ").strip()
    return titular, saldo

def pedir_id_cuenta():
    try:
        id_cuenta = int(input("ID cuenta: ").strip())
        return id_cuenta
    except ValueError:
        print("Error: ID inválido")
        return None
    
def pedir_monto_deposito():
    try:
        monto = float(input("Monto a depositar: ").strip())
        return monto
    except ValueError:
        print("Error: Monto inválido")
        return None

def pedir_monto_retiro():
    try:
        monto = float(input("Monto a retirar: ").strip())
        return monto
    except ValueError:
        print("Error: Monto inválido")
        return None

def pedir_titular_busqueda():
    titular = input("Titular: ").strip()
    return titular

def finalizar_programa():
    print("Finalizando programa.")

def opcion_invalida():
    print("Opción inválida.")

def elegir_opcion():
    opcion = input("Seleccione una opción: ").strip()
    return opcion