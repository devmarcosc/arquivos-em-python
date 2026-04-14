from datetime import datetime

def gerar_log():
    mensagem = ('atendimento registrado com sucesso')
    data = datetime.now()
    print(f'[{data}] {mensagem}')

gerar_log()