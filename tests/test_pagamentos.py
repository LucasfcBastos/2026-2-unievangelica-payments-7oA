import sys
import os
import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.pagamentos import (
    calcular_desconto,
    aplicar_juros_atraso,
    validar_metodo_pagamento,
    processar_reembolso
)

@pytest.fixture
def valor_base():
    return 100

@pytest.fixture
def valor_alto():
    return 200

@pytest.fixture
def desconto_padrao():
    return 10

@pytest.fixture
def juros_padrao():
    return 5

def test_calcular_desconto(valor_base, valor_alto):
    assert calcular_desconto(valor_base, 10) == 90
    assert calcular_desconto(valor_alto, 50) == 100


def test_aplicar_juros_atraso(valor_base, juros_padrao):
    assert aplicar_juros_atraso(valor_base, juros_padrao) == 105
    assert aplicar_juros_atraso(valor_base, 0) == 100


@pytest.mark.parametrize("metodo, esperado", [
    ("pix", True),
    ("boleto", True),
    ("dinheiro", False),
    ("cheque", False)
])
def test_validar_metodo_pagamento(metodo, esperado):
    assert validar_metodo_pagamento(metodo) == esperado


def test_processar_reembolso(valor_base):
    assert processar_reembolso(valor_base, 50) == 50

@pytest.mark.xfail(reason="Sistema ainda não trata reembolso negativo corretamente")
def test_reembolso_invalido(valor_base):
    assert processar_reembolso(valor_base, 150) == -1