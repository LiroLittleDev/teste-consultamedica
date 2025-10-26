import pytest
from src.paciente import Paciente

def test_cria_paciente_valido():
    p = Paciente("Maria", "12345678901")
    assert p.nome == "Maria"
    assert p.cpf == "12345678901"
    assert p.ativo is True

def test_cpf_invalido_gera_value_error():
    with pytest.raises(ValueError):
        Paciente("João", "123")  # cpf curto
    with pytest.raises(ValueError):
        Paciente("Ana", "abcdefghijk")  # não numérico
