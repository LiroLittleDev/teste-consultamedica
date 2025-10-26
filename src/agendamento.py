class Agendamento:
    STATUS_CRIADO = "CRIADO"
    STATUS_CONFIRMADO = "CONFIRMADO"
    STATUS_REALIZADO = "REALIZADO"
    STATUS_CANCELADO = "CANCELADO"

    def __init__(self, paciente, medico, horario: str):
        self.paciente = paciente
        self.medico = medico
        self.horario = horario
        self.status = Agendamento.STATUS_CRIADO

    def confirmar(self):
        if not self.paciente.ativo:
            raise ValueError("Paciente inativo não pode confirmar agendamento")
        if not self.medico.disponivel(self.horario):
            raise ValueError("Médico não disponível nesse horário")
        # remover horário do médico
        self.medico.remover_horario(self.horario)
        self.status = Agendamento.STATUS_CONFIRMADO

    def realizar(self):
        if self.status != Agendamento.STATUS_CONFIRMADO:
            raise ValueError("Só é possível realizar um agendamento confirmado")
        self.status = Agendamento.STATUS_REALIZADO

    def cancelar(self):
        # pode cancelar em qualquer estado;
        # regra: se já foi REALIZADO não devolve horário
        self.status = Agendamento.STATUS_CANCELADO
