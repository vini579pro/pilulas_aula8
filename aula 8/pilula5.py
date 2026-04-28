def processar_consultas(registros):
    tempos = {}
    cont = {}
    status = {}
    for reg in registros:
        p = reg["paciente"]
        if p not in tempos:
            tempos[p] = 0
            cont[p] = 0
        tempos[p] += reg["tempo"]
        cont[p] += 1
    
    for p in tempos:
        t = tempos[p]
        if t < 2:
            status[p] = "leve"
        elif t < 5:
            status[p] = "moderado"
        else:
            status[p] = "critico"
    
    for p in tempos:
        print(f"{p} | tempo: {tempos[p]} quantidade: {cont[p]} | status: {status[p]}")

def main():
    registro = [
        {"paciente": "ana", "tempo": 1},
        {"paciente": "ana", "tempo": 2},
        {"paciente": "carlos", "tempo": 4}
    ]
    processar_consultas(registro)

main()
