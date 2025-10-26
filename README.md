# Como testar este projeto (guia rápido)

Este README mostra, passo-a-passo, como ativar o ambiente, rodar os testes com `pytest`, gerar cobertura com `pytest-cov` e inspecionar relatórios. As instruções abaixo usam PowerShell (Windows) e pressupõem que há um ambiente virtual em `.venv` na raiz do projeto.

## 1 Pré-requisitos
- Python 3.8+ instalado
- Um virtualenv na pasta `.venv` com dependências instaladas (se não houver, veja dicas abaixo)
- Dependências do projeto listadas em `requirements.txt`

Se precisar criar/instalar dependências:
```powershell
# criar venv (se ainda não existir)
python -m venv .venv
# ativar
& .venv\Scripts\Activate.ps1
# instalar dependências
python -m pip install -r requirements.txt
 # Comandos essenciais (PowerShell)

 ```powershell
 # Ativar venv
 & .venv\Scripts\Activate.ps1

 # Instalar dependências (se necessário)
 python -m pip install -r requirements.txt

 # Rodar todos os testes
 python -m pytest -q

 # Rodar um arquivo de testes
 python -m pytest tests/test_paciente.py -q

 # Rodar um teste específico
 python -m pytest tests/test_agendamento.py::test_confirmar_remove_horario -q

 # Rodar com cobertura (texto)
 python -m pytest --cov=src --cov-report=term-missing

 # Gerar relatório HTML de cobertura
 python -m pytest --cov=src --cov-report=html

 # Gerar relatório HTML de testes (pytest-html)
 pytest --html=report.html --self-contained-html

 # Abrir relatório de testes (PowerShell)
 Invoke-Item .\report.html

 # Abrir relatório de cobertura HTML (PowerShell)
 Invoke-Item .\htmlcov\index.html

 # Verificar sintaxe rapidamente
 python -m py_compile src\paciente.py
 python -m py_compile src\medico.py
 python -m py_compile src\agendamento.py
 ```
Isso mostra a porcentagem de cobertura por arquivo e quais linhas não foram executadas (se houver).
Obrigado!
