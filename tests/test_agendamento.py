import pytest
from src.paciente import Paciente
from src.medico import Medico
from src.agendamento import Agendamento

def test_confirmar_remove_horario_e_muda_status():
    p = Paciente("João", "12345678901")
    m = Medico("Ana", "Cardio")
    m.adicionar_horario("2025-10-20 10:00")
    ag = Agendamento(p, m, "2025-10-20 10:00")
    ag.confirmar()
    assert ag.status == Agendamento.STATUS_CONFIRMADO
    assert not m.disponivel("2025-10-20 10:00")

def test_confirmar_falha_se_medico_indisponivel():
    p = Paciente("João", "12345678901")
    m = Medico("Ana", "Cardio")
    ag = Agendamento(p, m, "2025-10-20 10:00")
    with pytest.raises(ValueError):
        ag.confirmar()

def test_confirmar_falha_se_paciente_inativo():
    p = Paciente("João", "12345678901", ativo=False)
    m = Medico("Ana", "Cardio")
    m.adicionar_horario("2025-10-20 10:00")
    ag = Agendamento(p, m, "2025-10-20 10:00")
    with pytest.raises(ValueError):
        ag.confirmar()

def test_realizar_somente_quando_confirmado():
    p = Paciente("João", "12345678901")
    m = Medico("Ana", "Cardio")
    m.adicionar_horario("2025-10-20 10:00")
    ag = Agendamento(p, m, "2025-10-20 10:00")
    with pytest.raises(ValueError):
        ag.realizar()
    ag.confirmar()
    ag.realizar()
    assert ag.status == Agendamento.STATUS_REALIZADO

def test_cancelar_nao_devolve_se_realizado():
    p = Paciente("João", "12345678901")
    m = Medico("Ana", "Cardio")
    m.adicionar_horario("2025-10-20 10:00")
    ag = Agendamento(p, m, "2025-10-20 10:00")
    ag.confirmar()
    ag.realizar()
    ag.cancelar()
    assert ag.status == Agendamento.STATUS_CANCELADO
    # garantir que não volta horario após realizado
    assert not m.disponivel("2025-10-20 10:00")