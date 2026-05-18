from xmlrpc.server import SimpleXMLRPCServer
from datetime import datetime

HOST = "127.0.0.1"
PORT = 8000

historial_calculos = []

def categorizar_imc(imc):
    if imc < 18.5:
        return "Bajo peso"
    elif imc < 25:
        return "Normal"
    elif imc < 30:
        return "Sobrepeso"
    else:
        return "Obesidad"

def calcular_imc(peso_kg, altura_m):
    # Validacion de tipo
    try:
        peso = float(peso_kg)
        altura = float(altura_m)
    except (TypeError, ValueError):
        return {
            "ok": False,
            "error": "Los parametros deben ser numericos (peso_kg y altura_m)."
        }

    # Validacion de negocio
    if peso <= 0 or altura <= 0:
        return {
            "ok": False,
            "error": "Peso y altura deben ser mayores que cero."
        }

    imc = round(peso / (altura ** 2), 2)
    categoria = categorizar_imc(imc)

    registro = {
        "fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "peso_kg": peso,
        "altura_m": altura,
        "imc": imc,
        "categoria": categoria
    }

    historial_calculos.append(registro)

    # Mantener solo los ultimos 5
    if len(historial_calculos) > 5:
        historial_calculos.pop(0)

    return {
        "ok": True,
        "imc": imc,
        "categoria": categoria
    }

def historial():
    return historial_calculos

def main():
    server = SimpleXMLRPCServer((HOST, PORT), allow_none=True, logRequests=True)
    server.register_function(calcular_imc, "calcular_imc")
    server.register_function(historial, "historial")

    print(f"Servidor RPC activo en {HOST}:{PORT}")
    server.serve_forever()

if __name__ == "__main__":
    main()