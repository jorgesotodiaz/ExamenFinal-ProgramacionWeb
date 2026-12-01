from flask import Flask, render_template, request

app = Flask(__name__)


@app.route('/')
def inicio():
    return render_template('index.html')


@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    resultado = None
    error = None

    if request.method == 'POST':
        try:
            nombre = request.form['nombre'].strip()
            edad = int(request.form['edad'])
            cantidad = int(request.form['cantidad'])

            if not nombre or edad < 0 or cantidad <= 0:
                error = "Ingresa datos válidos."
            else:
                precio = 9000
                subtotal = cantidad * precio

                if edad < 18:
                    descuento = 0
                elif edad <= 30:
                    descuento = 0.15
                else:
                    descuento = 0.25

                monto_descuento = int(subtotal * descuento)
                total = subtotal - monto_descuento

                resultado = {
                    'nombre': nombre,
                    'subtotal': subtotal,
                    'porcentaje': int(descuento * 100),
                    'descuento': monto_descuento,
                    'total': total
                }

        except ValueError:
            error = "Debes ingresar una edad y cantidad válidas."

    if resultado is not None:
        return render_template('resultado.html', resultado=resultado)

    return render_template('ejercicio1.html',
                           resultado=None, error=error)


@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    mensaje = None

    if request.method == 'POST':
        usuario = request.form['usuario'].strip()
        contrasena = request.form['contrasena']

        if usuario == 'juan' and contrasena == 'admin':
            mensaje = 'Bienvenido administrador juan'
        elif usuario == 'pepe' and contrasena == 'user':
            mensaje = 'Bienvenido usuario pepe'
        else:
            mensaje = 'Usuario o contraseña incorrectos'

    return render_template('ejercicio2.html', mensaje=mensaje)




if __name__ == '__main__':
    app.run(debug=True)