import pytest
from src.medico import Medico

def test_adicionar_e_verificar_horario():
    m = Medico("Ana", "Cardio")
    m.adicionar_horario("2025-10-20 10:00")
    assert m.disponivel("2025-10-20 10:00")

def test_adicionar_duplicado_raise():
    m = Medico("Ana", "Cardio")
    m.adicionar_horario("2025-10-20 10:00")
    with pytest.raises(ValueError):
        m.adicionar_horario("2025-10-20 10:00")

def test_remover_inexistente_raise():
    m = Medico("Ana", "Cardio")
    with pytest.raises(ValueError):
        m.remover_horario("2025-10-20 11:00")