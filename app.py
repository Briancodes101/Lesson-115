from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
# calculate the BMI
def index():
    weight = request.form.get('weight')
    height = request.form.get('height')

    if request.method == 'POST':
        if not weight or not height:
            return render_template('index.html', error="Please provide both weight and height.")
        try:
            weight = float(weight)
            height = float(height)
        except ValueError:
            return render_template('index.html', error="Invalid input. Please enter numeric values.")

        if height <= 0:
            return render_template('index.html', error="Height must be greater than zero.")

        bmi = calculate_bmi(weight, height)
        return render_template('index.html', bmi=bmi)
    return render_template('index.html')

def calculate_bmi(weight, height):
    height_m = height / 100  # Convert cm to meters
    bmi = weight / (height_m ** 2)
    return round(bmi, 2)#

if __name__ == '__main__':
    app.run(debug=True)