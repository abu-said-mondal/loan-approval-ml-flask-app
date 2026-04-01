# 🚀 Loan Approval Prediction System

An end-to-end Machine Learning web application that predicts whether a loan will be approved or not using user input data.

---

## 📌 Project Overview

This project is a complete ML deployment pipeline where a trained model is integrated with a Flask web application.
Users can input their financial and personal details, and the system predicts loan approval in real-time.

---

## 🧠 Features

* 🔹 Machine Learning-based prediction
* 🔹 Flask web application
* 🔹 Pipeline-based preprocessing (OneHot Encoding + Scaling)
* 🔹 Real-time prediction from user input
* 🔹 Clean and simple UI

---

## 🛠️ Tech Stack

* **Frontend:** HTML, CSS
* **Backend:** Flask (Python)
* **Machine Learning:** Scikit-learn
* **Libraries:** Pandas, NumPy

---

## ⚙️ Machine Learning Details

* Model: Gaussian Naive Bayes
* Preprocessing:

  * OneHot Encoding for categorical features
  * Standard Scaling for numerical features
* Pipeline used to ensure consistent preprocessing during training and prediction

---

## 📁 Project Structure

```
project/
│
├── app.py
├── model.pkl
├── requirements.txt
└── templates/
    └── index.html
```

---

## ▶️ How to Run

### 1. Clone the repository

```
git clone https://github.com/your-username/loan-approval-ml-flask-app.git
cd loan-approval-ml-flask-app
```

### 2. Install dependencies

```
pip install -r requirements.txt
```

### 3. Run the Flask app

```
python app.py
```

### 4. Open in browser

```
http://127.0.0.1:5000/
```

---

## 📊 Input Features

* Applicant Income
* Coapplicant Income
* Age
* Dependents
* Credit Score
* Existing Loans
* DTI Ratio
* Savings
* Collateral Value
* Loan Amount
* Loan Term
* Employment Status
* Marital Status
* Loan Purpose
* Property Area
* Education Level
* Gender
* Employer Category

---

## 🎯 Output

* ✅ Loan Approved
* ❌ Loan Not Approved

---

## 💡 Key Highlights

* ✔️ No feature mismatch due to pipeline
* ✔️ Scalable and production-ready structure
* ✔️ Clean separation of frontend and backend
* ✔️ Easy to extend and improve

---

## 🚀 Future Improvements

* Add better UI (Bootstrap / Tailwind)
* Add model comparison (Logistic Regression, KNN, etc.)
* Add user authentication

---

## 👨‍💻 Author

**Abu Said Anowar Mondal**
B.Tech IT Student | ML & Full Stack Enthusiast

---

## ⭐ If you like this project

Give it a ⭐ on GitHub!
