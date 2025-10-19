from flask import Flask, render_template, request, redirect, url_for
import pickle, os
import numpy as np

app = Flask(__name__, template_folder='templates', static_folder='static')

MODEL_PATH = os.path.join(os.path.dirname(__file__), 'model.pkl')
if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError("model.pkl not found. Run 'python model.py' to create it.")

with open(MODEL_PATH, 'rb') as f:
    model = pickle.load(f)

def pattern_from_intensity(intensity, days):
    if intensity == 1:
        pattern = ['Light'] * days
        if days >= 3:
            pattern[0] = 'Medium'
    elif intensity == 2:
        pattern = []
        for i in range(days):
            if i < max(1, days//3):
                pattern.append('Medium')
            elif i < max(2, 2*days//3):
                pattern.append('Light')
            else:
                pattern.append('Medium')
    else:
        pattern = []
        for i in range(days):
            if i < max(1, days//2):
                pattern.append('Heavy')
            elif i < days-1:
                pattern.append('Medium')
            else:
                pattern.append('Light')
    return pattern

@app.route('/', methods=['GET'])
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        last1 = int(request.form.get('last1'))
        last2 = int(request.form.get('last2'))
        last3 = int(request.form.get('last3'))
        period_days = int(request.form.get('period_days', 5))
        features = np.array([last1, last2, last3]).reshape(1, -1)
        pred = model.predict(features)[0]
        mapping = {1: 'Light', 2: 'Medium', 3: 'Heavy'}
        pred_label = mapping.get(int(pred), 'Medium')
        per_day = pattern_from_intensity(int(pred), period_days)
        return render_template('result.html', prediction=pred_label, per_day=per_day, period_days=period_days)
    except Exception as e:
        return f"Error: {str(e)}", 400

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')
