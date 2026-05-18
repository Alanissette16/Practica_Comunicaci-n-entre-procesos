import xmlrpc.client

HOST = "127.0.0.1"
PORT = 8000

def main():
    proxy = xmlrpc.client.ServerProxy(f"http://{HOST}:{PORT}/", allow_none=True)

    pruebas = [
        (70, 1.75),   # valido
        (50, 1.60),   # valido
        (90, 1.70),   # valido
        (-10, 1.70),  # error: peso negativo
        (70, 0),      # error: altura cero
        ("abc", 1.70) # error: tipo invalido
    ]

    print(" PRUEBAS calcular_imc ")
    for i, (peso, altura) in enumerate(pruebas, start=1):
        respuesta = proxy.calcular_imc(peso, altura)
        print(f"\nPrueba {i}: peso={peso}, altura={altura}")
        print("Respuesta:", respuesta)

    print("\n---- HISTORIAL (validos) ------")
    hist = proxy.historial()
    for i, item in enumerate(hist, start=1):
        print(
            f"{i}. {item['fecha']} | peso={item['peso_kg']} | "
            f"altura={item['altura_m']} | imc={item['imc']} | "
            f"categoria={item['categoria']}"
        )

if __name__ == "__main__":
    main()