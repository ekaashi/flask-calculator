from flask import Flask, render_template, request


app = Flask(
    __name__,
    template_folder="templates",
    static_folder="static"
)
app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/math', methods=['POST'])
def math_ops():

    num1 = int(request.form['num1'])
    num2 = int(request.form['num2'])
    ops = request.form['operation']

    if ops == 'add':
        r = num1 + num2
        result = "The sum of " + str(num1) + " and " + str(num2) + " is " + str(r)

    elif ops == 'subtract':
        r = num1 - num2
        result = "The subtraction of " + str(num1) + " and " + str(num2) + " is " + str(r)

    elif ops == 'multiply':
        r = num1 * num2
        result = "The multiplication of " + str(num1) + " and " + str(num2) + " is " + str(r)

    elif ops == 'divide':
        if num2 == 0:
            result = "Division by zero is not allowed"
        else:
            r = num1 / num2
            result = "The division of " + str(num1) + " and " + str(num2) + " is " + str(r)

    return render_template('results.html', result=result)


if __name__ == '__main__':
    app.run(debug=True)

import os

print(os.getcwd())
