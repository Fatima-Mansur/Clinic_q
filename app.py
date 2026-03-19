from flask import Flask, render_template, request, redirect
from models import Patient, ClinicQueue

app = Flask(__name__)
clinic = ClinicQueue()

@app.route('/')
def home():
    return render_template('index.html', queue=clinic.get_queue(), total=clinic.total_seen())

@app.route('/add', methods=['GET', 'POST'])
def add_patient():
    if request.method == 'POST':
        name = request.form['name']
        age = request.form['age']
        problem = request.form['problem']

        patient = Patient(name, age, problem)
        clinic.add_patient(patient)

        return redirect('/')
    
    return render_template('add.html')

@app.route('/attend')
def attend():
    clinic.attend_patient()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)