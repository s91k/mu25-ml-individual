from flask import Flask, request
import joblib
import pandas as pd

app = Flask(__name__)

model = joblib.load("model.joblib")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    floatParameters = [
        "PM2.5", 
        "PM10", 
        "SO2", 
        "NO2", 
        "CO", 
        "WSPM", 
        "PM2.5_diff", 
        "PM10_diff", 
        "SO2_diff", 
        "NO2_diff", 
        "CO_diff", 
        "WSPM_diff"
    ]
    
    intParameters = [ "hour", "month"]

    if not data:
        return "Empty body", 400

    x = []

    for p in intParameters:
        if p not in data:
            return f"{p} not found", 400
        
        try: 
            x.append(int(data[p]))
        except ValueError:
            return f"{p} must be of type int", 400

    for p in floatParameters:
        if p not in data:
            return f"{p} not found", 400
        
        try: 
            x.append(float(data[p]))
        except ValueError:
            return f"{p} must be of type float", 400

    p = pd.DataFrame([x], columns=[intParameters + floatParameters])
    f = model.predict(p)

    return {
        "future_PM2.5": str(f.item())
    }, 200

if __name__ == "__main__":
    app.run(debug=True)