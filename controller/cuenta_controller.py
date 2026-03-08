from model.cuenta import Cuenta
from view import consola

def ejecutar():
    while True:
        consola.menu()
        opcion = consola.elegir_opcion()
        if opcion == "1":
            titular, saldo = consola.pedir_datos_cuenta()
            Cuenta.crear_cuenta(titular, saldo)
            
        elif opcion == "2":
            consola.listar_cuentas()
           
        elif opcion == "3":
            id_cuenta = consola.pedir_id_cuenta()
            monto = consola.pedir_monto_deposito()
            Cuenta.depositar(id_cuenta, monto)
            
        elif opcion == "4":
            id_cuenta = consola.pedir_id_cuenta()
            monto = consola.pedir_monto_retiro()
            Cuenta.retirar(id_cuenta, monto)
            
        elif opcion == "5":
            titular = consola.pedir_titular_busqueda()
            encontrados = cuenta.Cuenta.buscar_cuenta_por_titular(titular)
            consola.listar_cuentas_por_titular(encontrados)
            
        elif opcion == "0":
            consola.finalizar_programa()
            
        else:
                consola.opcion_invalida()
        