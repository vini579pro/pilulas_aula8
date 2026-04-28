def especialidadeTop(consultas):
    cont = {}
    for c in consultas:
        esp = c["especialidade"]
        if esp not in cont:
            cont[esp] = 0
        cont[esp] += 1
    maior_esp = " "
    max_valor = -1
    for esp in cont:
        if cont[esp] > max_valor:
            max_valor = cont[esp]
            maior_esp = esp 
    
    return maior_esp

def main():
    consultar = [
        {"paciente": "ana", "especialidade": "Cardiologia"},
        {"paciente": "carlos", "especialidade": "ortopedia"},
        {"paciente": "Beatriz", "especialidade": "Cardiologia"},
        {"paciente": "João", "especialidade": "Cardiologia"}
    ]
    print(especialidadeTop(consultar))

main()