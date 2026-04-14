from datetime import datetime
import time

class Atendimento:
    def __init__(self, nome_aluno, tipo):
        self.nome_aluno = nome_aluno
        self.tipo = tipo
        self.data_hora = None

    def registrar_atendimento(self):
        print("iniciando atendimento...")
        time.sleep(1)

        print("coletando dados...")
        time.sleep(1)

        # registra data e hora atual
        self.data_hora = datetime.now()

        print("processando atendimento...")
        time.sleep(1)

        print("atendimento registrado com sucesso!")
        print(f"aluno: {self.nome_aluno}")
        print(f"tipo: {self.tipo}")
        print(f"data/hora: {self.data_hora.strftime('%d/%m/%Y %H:%M:%S')}")


# exemplo de uso
atendimento1 = Atendimento("marcos", "dúvida")
atendimento1.registrar_atendimento()