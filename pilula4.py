def atualizar_historico(historico, paciente):
    if paciente in historico:
        historico.remove(paciente)
    historico.append(paciente)
    return historico

def main():
    historico = ['ana','guilherme', 'denilson']
    novo = 'guilherme' 
    print(historico)
    historico = atualizar_historico(historico, novo)
    print(f'paciente retornando: {novo}')
    print(f'historico atualizado: {historico}')
    
    main()