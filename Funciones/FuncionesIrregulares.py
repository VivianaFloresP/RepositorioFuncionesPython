def numeroinvertido(clave):
    invertida = 0

    while clave > 0:
        digito = clave % 10
        invertida = invertida * 10 + digito
        clave = clave // 10

    print(f"Clave invertida: {invertida}")
