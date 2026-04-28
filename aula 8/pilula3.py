def atender(fila):
    if len(fila) == 0:
        print("fila vazia")
        return fila
    paciente = fila.pop(0)
    print(f"atendimento {paciente}")
    return fila

def main():
    fila = ["ana", "carlos", "Beatriz", "João"]
    print(f"fila inicial {fila}")
    fila = atender(fila)
    print(f"fila alterada {fila}")

main()