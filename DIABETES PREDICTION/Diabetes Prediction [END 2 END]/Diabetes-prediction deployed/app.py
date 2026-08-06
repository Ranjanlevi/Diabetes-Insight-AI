
from flask import Flask, render_template, request
import os
import sys
import pickle
import numpy as np

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, 'diabetes-prediction-rfc-model.pkl')

try:
    with open(MODEL_PATH, 'rb') as model_file:
        classifier = pickle.load(model_file)
except ModuleNotFoundError as exc:
    if 'sklearn.ensemble.forest' in str(exc) or 'sklearn.tree.tree' in str(exc):
        import sklearn.ensemble._forest as forest_module
        import sklearn.tree._tree as tree_module
        sys.modules['sklearn.ensemble.forest'] = forest_module
        sys.modules['sklearn.tree.tree'] = tree_module
        with open(MODEL_PATH, 'rb') as model_file:
            classifier = pickle.load(model_file)
    else:
        raise

app = Flask(__name__)

@app.route('/')
def home():
	return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if request.method == 'POST':
        preg = int(request.form['pregnancies'])
        glucose = int(request.form['glucose'])
        bp = int(request.form['bloodpressure'])
        st = int(request.form['skinthickness'])
        insulin = int(request.form['insulin'])
        bmi = float(request.form['bmi'])
        dpf = float(request.form['dpf'])
        age = int(request.form['age'])
        
        data = np.array([[preg, glucose, bp, st, insulin, bmi, dpf, age]])
        my_prediction = classifier.predict(data)
        
        return render_template('result.html', prediction=my_prediction)

if __name__ == '__main__':
    app.run(host='0.0.0.0', debug=False)