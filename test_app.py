import pytest

from app import app


@pytest.fixture
def cliente():
    return app.test_client()


def test_abre_calculadora(cliente):
    respuesta = cliente.get("/")
    contenido = respuesta.get_data(as_text=True)
    assert respuesta.status_code == 200
    assert "Calculadora web" in contenido
    assert "{{" not in contenido
    assert "{%" not in contenido
    assert '<option value="dividir">Dividir</option>' in contenido


@pytest.mark.parametrize(("operacion", "esperado"), [
    ("sumar", "10"), ("restar", "6"), ("multiplicar", "16"), ("dividir", "4"),
])
def test_calcula_desde_formulario(cliente, operacion, esperado):
    respuesta = cliente.post("/", data={"a": "8", "b": "2", "operacion": operacion})
    assert respuesta.status_code == 200
    assert f'data-resultado="{esperado}"' in respuesta.get_data(as_text=True)


@pytest.mark.parametrize(("a", "b", "operacion", "mensaje"), [
    ("8", "0", "dividir", "No se puede dividir por cero."),
    ("texto", "2", "sumar", "Ingresa dos números válidos."),
    ("NaN", "2", "sumar", "Ingresa dos números finitos."),
    ("8", "2", "potencia", "Selecciona una operación válida."),
    ("1e308", "1e308", "multiplicar", "El resultado está fuera del rango permitido."),
])
def test_formulario_invalido(cliente, a, b, operacion, mensaje):
    respuesta = cliente.post("/", data={"a": a, "b": b, "operacion": operacion})
    assert respuesta.status_code == 400
    assert mensaje in respuesta.get_data(as_text=True)
