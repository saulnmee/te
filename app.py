from flask import Flask, render_template, request
from entidades.numero import Numero

app = Flask(__name__)

@app.route('/sorteo')
def sorteo():
    return render_template('sorteo.html')

@app.route('/sorteo_aleatorio', methods= ['POST'])
def sorteo_aleatorio():

    try:
        valor = int(request.form.get('value'))


        
        num1 =  int(request.form.get('value1'))
        num2 =  int(request.form.get('value2'))
        num3 =  int(request.form.get('value3'))

        numeros = (num1,num2,num3)
        
        
        
        return render_template('sorteo.html', resultado = resultado)
    except(ValueError):
        return render_template('sorteo.html', resultado = None)


if __name__ == '__main__':
    app.run(debug = True)

            