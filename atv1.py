import random

def cadastrar_aluno():
    alunos = []
    for i in range(5):
        nome = input(f'digite o nome do aluno {i+1}: ')
        alunos.append(nome)
    return alunos

def sortear_aluno(lista):
    sorteado = random.choice(lista)
    return sorteado

lista_alunos = cadastrar_aluno()
resultado = sortear_aluno( lista_alunos)
print ("aluno sorteado:", resultado)