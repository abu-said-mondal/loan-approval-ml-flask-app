from flask import Flask, request, render_template
import pandas as pd
import pickle

app = Flask(__name__)

# Load model (pipeline)
model = pickle.load(open("model.pkl", "rb"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.form.to_dict()

    # Convert to DataFrame
    input_df = pd.DataFrame([data])

    # Convert numeric columns
    numeric_cols = [
        "Applicant_Income", "Coapplicant_Income", "Age", "Dependents",
        "Credit_Score", "Existing_Loans", "DTI_Ratio", "Savings",
        "Collateral_Value", "Loan_Amount", "Loan_Term"
    ]

    for col in numeric_cols:
        input_df[col] = input_df[col].astype(float)

    prediction = model.predict(input_df)

    result = "Loan Approved ✅" if prediction[0] == 1 else "Loan Not Approved ❌"

    return render_template("index.html", prediction_text=result)


if __name__ == "__main__":
    app.run(debug=True, port=8000)