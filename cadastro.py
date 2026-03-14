def inserir(nome, nota):
    aluno = {
        "nome": nome,
        "nota": nota,
        "status": "aprovado" if nota >= 6 else "reprovado"
    }
    return aluno

def exibir_detalhes(aluno): 
    print("-" * 10)
    print(f"aluno: {aluno['nome']} \n")
    print(f"nota: {aluno['nota']} \n")
    print(f"situação: {aluno['status']}")
    print("-" * 10)


nome = input("Digite o nome do aluno: ")
nota = float(input("Digite a nota do aluno: "))

aluno = inserir(nome, nota)  
exibir_detalhes(aluno) 