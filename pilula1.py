def ranking_prioridade(pacientes):
    ranking = []
    for paciente in pacientes:
        pontos = 0
        if paciente['gravidade'] >=4:
            pontos += 3
        elif paciente['gravidade'] >= 2:
            pontos += 2 
        if paciente['idade'] >= 60:
            pontos += 2 
        ranking.append({'nome':paciente['nome'],'pontos':pontos})
    
    for i in range(len(ranking)):
        for j in range(i + 1,len(ranking)):
            if ranking[i]['pontos'] < ranking[j]['pontos']:
                ranking[i], ranking[j] = ranking[j], ranking[i]
                
    for i in range(len(ranking)):
        print(f'{i+1} - {ranking[i]['nome']}, {ranking[i]['pontos']}')
        
        

def main():
    pacientes = [
        {'nome':'ana'  , 'idade':70 , 'gravidade' : 3},
        {'nome':'carlos'  , 'idade':40 , 'gravidade' : 5},
        {'nome':'beatriz'  , 'idade':65 , 'gravidade' : 2},
        {'nome':'joão'  , 'idade':30 , 'gravidade' : 1},
    ]
    print(pacientes[0]['nome'])
    
main() 
        