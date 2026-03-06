from datetime import datetime
CONTADOR = 1
BD = {}  # "base de datos" en memoria: id -> cuenta (diccionario)
class Cuenta:
    def __init__(self, titular, saldo_inicial):
        self.titular = titular
        self.saldo_inicial = saldo_inicial

    def crear_cuenta(titular, saldo_inicial=0):
        global CONTADOR

        if titular == "":
            return None, "Error: el titular no puede estar vacío"
        try:
            saldo_inicial = float(saldo_inicial)
        except ValueError:
            return None, "Error: saldo inicial inválido"
        if saldo_inicial < 0:
            
            return None, "Error: el saldo inicial no puede ser negativo"
        cuenta = {
            "id": CONTADOR,
            "titular": titular,
            "saldo": saldo_inicial,
            "creada": str(datetime.now()),
        }
        BD[CONTADOR] = cuenta
        CONTADOR = CONTADOR + 1
        return cuenta
    
    

    def depositar(id_cuenta, monto):
        if id_cuenta not in BD:
            return False, "Error: cuenta no existe"
        try:
            monto = float(monto)
        except ValueError:
            return False, "Error: monto inválido"
        if monto <= 0:
            return False, "Error: el monto debe ser mayor que cero"
        BD[id_cuenta]["saldo"] = BD[id_cuenta]["saldo"] + monto
        return True, "Depósito realizado. Nuevo saldo: " + str(BD[id_cuenta]["saldo"])
    
    def retirar(id_cuenta, monto):
        if id_cuenta not in BD:
            return False, "Error: cuenta no existe"
        try:
            monto = float(monto)
        except ValueError:
            return False, "Error: monto inválido"
        if monto <= 0:
            return False, "Error: el monto debe ser mayor que cero"
        try:
            monto = float(monto)
        except ValueError:
            return False, "Error: monto inválido"
        if monto <= 0:
            return False, "Error: el monto debe ser mayor que cero"
        if BD[id_cuenta]["saldo"] < monto:
            return False, "Error: saldo insuficiente"
        BD[id_cuenta]["saldo"] = BD[id_cuenta]["saldo"] - monto
        return True, "Retiro realizado. Nuevo saldo: " + str(BD[id_cuenta]["saldo"])

    def buscar_cuenta_por_titular(nombre):
        res = []
        for k in BD:
            if BD[k]["titular"].lower() == nombre.lower():
                res.append(BD[k])
        return res
