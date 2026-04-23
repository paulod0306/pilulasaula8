def processar_consultas(registros):
    tempos = {}
    cont = {}
    status = {}
    
    for reg in registros:
        p = reg['paciente']
        if p not in tempos:
            tempos[p] = 0
            cont[p] = 0 
        tempos [p] += reg['tempo']
        cont[p] += 1
        
        for paciente in tempos:
            t = tempos[paciente] 
            if t < 2:
                status[paciente] = 'leve'
            elif t < 5:
                status[paciente] = 'moderado'
            else: 
                status[paciente] = 'critico'
                
        for paciente in tempos:
                print(f'paciente: {paciente}, tempo total {tempos[paciente]},qtd de consultas {cont[paciente]},status: {status[paciente]}  ')
    
    
    def main(): 
        registros = [
            {'paciente':'ana', 'tempo': 1}
            {'paciente':'ana', 'tempo': 2}
             {'paciente':'carlos', 'tempo': 4}
        ]
        processar_consultas(registros)
        main()
        
        