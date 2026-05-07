salario = float(input("¿DE CUANTO ES TU SALARIO?"))

if salario <= 123580.80:
    impuestos = salario * 0.0192
    print("Pagaras el total:", impuestos)
else:
    if salario <= 249243.12:
        impuestos = salario * 0.64
        print("PAGARAS TOTAL:", impuestos)
    else:
        if salario <= 392840.52:
            impuestos = salario * 0.1088
            print("PAGARAS EL TOTAL:", impuestos)
        else:
            if salario <= 750000.00:
                impuestos = salario * 0.16
                print("PAGARAS EL TOTAL:", impuestos)
            else:
                if salario >= 750000.01:
                    impuestos = salario * 0.1792
                    print("PAGARAS TOTAL:", impuestos)