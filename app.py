from flask import Flask,render_template,request
import joblib
app = Flask(__name__)
model = joblib.load("placement.pkl")
@app.route("/")
def home():
    return render_template("placement.html")
@app.route("/predict")
def predict():
    cgpa = float(request.args.get("cgpa"))
    aptitude = float(request.args.get("aptitude"))
    prediction = model.predict([[cgpa,aptitude]])
    if prediction[0] == 1:
        result = "Placed"
    else:
        result = "Not Placed"
    return render_template("placement.html",result=result)
app.run(debug=True,port=5003)