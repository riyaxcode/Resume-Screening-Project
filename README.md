# 📄 Resume Screening App

An AI-powered Resume Screening application built using **Python** and **Streamlit** that predicts the job category of a resume using Machine Learning and Natural Language Processing.

---

## 🚀 Project Overview

Recruiters receive thousands of resumes for different job roles.
This project uses **Machine Learning and NLP** to automatically classify resumes into job categories such as:

* Data Scientist
* Web Developer
* Java Developer
* DevOps Engineer
* HR
* Business Analyst
* Network Security Engineer
  and more.

The user simply uploads a resume and the system predicts the most relevant job category.

---

## 🧠 Technologies Used

* Python
* Streamlit
* Scikit-learn
* NLTK
* TF-IDF Vectorization
* Pickle
* PyPDF2
* Python-docx

---

## 📂 Project Structure

```
Resume-Screening-App
│
├── app.py                # Streamlit application
├── clf.pkl               # Trained ML model
├── tfidf.pkl             # TF-IDF vectorizer
├── encoder.pkl           # Label encoder
├── requirements.txt      # Project dependencies
└── README.md             # Project documentation
```

---

## ⚙️ Installation

Clone the repository:

```
git clone https://github.com/yourusername/resume-screening-app.git
```

Navigate to the project folder:

```
cd resume-screening-app
```

Install dependencies:

```
pip install -r requirements.txt
```

---

## ▶️ Run the Application

Start the Streamlit app:

```
streamlit run app.py
```

Then open the browser at:

```
http://localhost:8501
```

---

## 📊 Features

* Upload resumes in **PDF, DOCX, or TXT**
* Automatic **resume text extraction**
* Resume **text preprocessing**
* **Machine Learning prediction**
* Interactive **Streamlit UI**
* Fast resume category prediction

---

# Run this file to generate the model
python app.py