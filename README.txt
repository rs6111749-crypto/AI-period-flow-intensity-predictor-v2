Flow Predictor v2 (Option 2) - Ready-to-run project
-------------------------------------------------
What included:
- app.py           : Flask web app
- model.py         : trains a small Decision Tree and writes model.pkl
- model.pkl        : trained model (if created by running model.py)
- templates/       : index.html and result.html
- static/style.css : styling
- requirements.txt : Python dependencies
- dataset.csv      : sample data you can expand

How to run locally (simple recipe):
1. Unzip project and open the folder.
2. Install Python if you don't have it.
3. Open command prompt in this folder (type 'cmd' in address bar).
4. Run: pip install -r requirements.txt
5. Run: python model.py   # creates model.pkl
6. Run: python app.py
7. Open http://127.0.0.1:5000 in your browser

To deploy online: upload this repository to GitHub then connect to Render (as before).
