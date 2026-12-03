from math import isfinite

from flask import Flask, render_template, request

from calculadora import dividir, multiplicar, restar, sumar

app = Flask(__name__)
OPERACIONES = {
    "sumar": ("Sumar", sumar),
    "restar": ("Restar", restar),
    "multiplicar": ("Multiplicar", multiplicar),
    "dividir": ("Dividir", dividir),
}


@app.route("/", methods=["GET", "POST"])
def inicio():
    a = request.form.get("a", "")
    b = request.form.get("b", "")
    operacion = request.form.get("operacion", "sumar")
    resultado = error = None

    if request.method == "POST":
        if operacion not in OPERACIONES:
            error = "Selecciona una operación válida."
        else:
            try:
                primero, segundo = float(a), float(b)
            except ValueError:
                error = "Ingresa dos números válidos."
            else:
                if not (isfinite(primero) and isfinite(segundo)):
                    error = "Ingresa dos números finitos."
                else:
                    try:
                        resultado = OPERACIONES[operacion][1](primero, segundo)
                    except ValueError as exc:
                        error = str(exc)
                    else:
                        if not isfinite(resultado):
                            resultado = None
                            error = "El resultado está fuera del rango permitido."

    return render_template(
        "index.html", a=a, b=b, operacion=operacion, operaciones=OPERACIONES,
        resultado=resultado, error=error,
    ), 400 if error else 200
