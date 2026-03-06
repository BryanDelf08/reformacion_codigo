# ============================================================
# ACTIVIDAD – SCRIPT INICIAL (VERSIÓN SIN BUENAS PRÁCTICAS)
# ============================================================
# Qué hace este script:
#
# Este programa implementa un sistema muy simple de cuentas bancarias
# en consola. Permite:
#   1) Crear cuentas (titular + saldo inicial)
#   2) Consultar el listado de cuentas
#   3) Depositar dinero
#   4) Retirar dinero
#
# Importante:
# - Todo está en un solo archivo.
# - Mezcla lógica, datos y salida por consola.
# - No sigue estándares de estilo.
# - No tiene docstrings.
# - Usa nombres inconsistentes y estructura poco clara.
#
# El objetivo del taller es que el grupo:
# - Formatee el código y corrija problemas de estilo con Ruff
# - Agregue docstrings (modelo, controlador, vista)
# - Reestructure el proyecto a MVC:
#     model/cuenta.py
#     view/consola.py
#     controller/cuenta_controller.py
#     main.py
#
# Nota: este archivo debe seguir funcionando antes y después del refactor.
# ============================================================


from datetime import datetime

BD = {}  # "base de datos" en memoria: id -> cuenta (diccionario)
CONTADOR = 1

#Transferido
def crear_cuenta(titular, saldo_inicial=0):
    global CONTADOR
    if titular == "":
        print("Error: el titular no puede estar vacío")
        return None
    try:
        saldo_inicial = float(saldo_inicial)
    except ValueError:
        print("Error: saldo inicial inválido")
        return None
    if saldo_inicial < 0:
        print("Error: el saldo inicial no puede ser negativo")
        return None
    cuenta = {
        "id": CONTADOR,
        "titular": titular,
        "saldo": saldo_inicial,
        "creada": str(datetime.now()),
    }
    BD[CONTADOR] = cuenta
    CONTADOR = CONTADOR + 1
    print("Cuenta creada. ID:", cuenta["id"], "Titular:", cuenta["titular"], "Saldo:", cuenta["saldo"])
    return cuenta

#Transferido
def listar_cuentas():
    if len(BD) == 0:
        print("No hay cuentas registradas.")
        return
    print("Listado de cuentas")
    for k in BD:
        c = BD[k]
        print(" - ID:", c["id"], "Titular:", c["titular"], "Saldo:", c["saldo"])

#Transferido
def depositar(id_cuenta, monto):
    if id_cuenta not in BD:
        print("Error: cuenta no existe")
        return False
    try:
        monto = float(monto)
    except ValueError:
        print("Error: monto inválido")
        return False
    if monto <= 0:
        print("Error: el monto debe ser mayor que cero")
        return False
    BD[id_cuenta]["saldo"] = BD[id_cuenta]["saldo"] + monto
    print("Depósito realizado. Nuevo saldo:", BD[id_cuenta]["saldo"])
    return True

#Transferido
def retirar(id_cuenta, monto):
    if id_cuenta not in BD:
        print("Error: cuenta no existe")
        return False
    try:
        monto = float(monto)
    except ValueError:
        print("Error: monto inválido")
        return False
    if monto <= 0:
        print("Error: el monto debe ser mayor que cero")
        return False
    if BD[id_cuenta]["saldo"] < monto:
        print("Error: saldo insuficiente")
        return False
    BD[id_cuenta]["saldo"] = BD[id_cuenta]["saldo"] - monto
    print("Retiro realizado. Nuevo saldo:", BD[id_cuenta]["saldo"])
    return True

#Transferido
def buscar_cuenta_por_titular(nombre):
    res = []
    for k in BD:
        if BD[k]["titular"].lower() == nombre.lower():
            res.append(BD[k])
    return res

#Transferido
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


def main():
    while True:
        menu()
        opcion = input("Seleccione una opción: ").strip()
        if opcion == "1":
            titular = input("Titular: ").strip()
            saldo = input("Saldo inicial: ").strip()
            crear_cuenta(titular, saldo)
        elif opcion == "2":
            listar_cuentas()
        elif opcion == "3":
            try:
                id_cuenta = int(input("ID cuenta: ").strip())
            except ValueError:
                print("Error: ID inválido")
                continue
            monto = input("Monto a depositar: ").strip()
            depositar(id_cuenta, monto)
        elif opcion == "4":
            try:
                id_cuenta = int(input("ID cuenta: ").strip())
            except ValueError:
                print("Error: ID inválido")
                continue
            monto = input("Monto a retirar: ").strip()
            retirar(id_cuenta, monto)
        elif opcion == "5":
            titular = input("Titular: ").strip()
            encontrados = buscar_cuenta_por_titular(titular)
            if len(encontrados) == 0:
                print("No se encontraron cuentas para ese titular.")
            else:
                print("Cuentas encontradas:")
                for c in encontrados:
                    print(
                        " - ID:", c["id"], "Saldo:", c["saldo"], "Creada:", c["creada"]
                    )
        elif opcion == "0":
            print("Finalizando programa.")
            break
        else:
            print("Opción inválida.")


if __name__ == "__main__":
    main()
