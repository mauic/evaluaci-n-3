from flask import Flask, render_template, request

app = Flask(__name__)

def calcular_promedio(notas):
    return sum(notas) / len(notas)

def determinar_estado(promedio, porcentaje):
    if promedio >= 40 and porcentaje >= 75:
        return "APROBADO"
    return "REPROBADO"

def obtener_nombres_max(nombres):
    max_len = max(len(n) for n in nombres)
    ganadores = [n for n in nombres if len(n) == max_len]
    return ganadores, max_len

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    resultado = None
    errores = []

    if request.method == "POST":
        raw_n1 = request.form.get("nota1", "").strip()
        raw_n2 = request.form.get("nota2", "").strip()
        raw_n3 = request.form.get("nota3", "").strip()
        raw_por = request.form.get("porcentaje", "").strip()

        try:
            nota1 = float(raw_n1)
        except ValueError:
            errores.append("Nota 1 debe ser un número.")
            nota1 = None

        try:
            nota2 = float(raw_n2)
        except ValueError:
            errores.append("Nota 2 debe ser un número.")
            nota2 = None

        try:
            nota3 = float(raw_n3)
        except ValueError:
            errores.append("Nota 3 debe ser un número.")
            nota3 = None

        try:
            porcentaje = float(raw_por)
        except ValueError:
            errores.append("El porcentaje de asistencia debe ser un número.")
            porcentaje = None

        if nota1 is not None and not (10 <= nota1 <= 70):
            errores.append("Nota 1 debe estar entre 10 y 70.")
        if nota2 is not None and not (10 <= nota2 <= 70):
            errores.append("Nota 2 debe estar entre 10 y 70.")
        if nota3 is not None and not (10 <= nota3 <= 70):
            errores.append("Nota 3 debe estar entre 10 y 70.")
        if porcentaje is not None and not (0 <= porcentaje <= 100):
            errores.append("El porcentaje de asistencia debe estar entre 0 y 100.")

        if not errores:
            promedio = calcular_promedio([nota1, nota2, nota3])
            estado = determinar_estado(promedio, porcentaje)
            resultado = {
                "promedio": round(promedio, 1),
                "estado": estado,
                "porcentaje": porcentaje,
            }

    return render_template(
        "ejercicio1.html",
        resultado=resultado,
        errores=errores,
    )

@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    resultado = None
    errores = []

    if request.method == "POST":
        nombre1 = request.form.get("nombre1", "").strip()
        nombre2 = request.form.get("nombre2", "").strip()
        nombre3 = request.form.get("nombre3", "").strip()

        if not nombre1:
            errores.append("Nombre 1 es obligatorio.")
        if not nombre2:
            errores.append("Nombre 2 es obligatorio.")
        if not nombre3:
            errores.append("Nombre 3 es obligatorio.")

        nombres = [nombre1, nombre2, nombre3]
        nombres_no_vacios = [n for n in nombres if n]
        if len(nombres_no_vacios) == 3 and len(set(n.lower() for n in nombres_no_vacios)) < 3:
            errores.append("Los nombres deben ser diferentes.")

        if not errores:
            ganadores, max_len = obtener_nombres_max(nombres)
            resultado = {
                "ganadores": ganadores,
                "cantidad": max_len,
                "empate": len(ganadores) > 1,
            }

    return render_template(
        "ejercicio2.html",
        resultado=resultado,
        errores=errores,
    )

if __name__ == "__main__":
    app.run(debug=True)
