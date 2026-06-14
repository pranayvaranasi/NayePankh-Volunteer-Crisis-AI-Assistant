# 🕊️ NayePankh Volunteer & Crisis AI Assistant

## 📌 Overview
This project is an AI-powered web application built specifically for the **NayePankh Foundation**. It is designed to automate the triage of incoming crisis or volunteer requests and provide an interactive chatbot interface to assist volunteers. By automating these initial touchpoints, the application helps free up the core team to focus on critical ground-level operations.

## ✨ Features
* **Machine Learning Triage System:** Uses a custom NLP Machine Learning pipeline (TF-IDF Vectorizer + Multinomial Naive Bayes) trained via `scikit-learn` to instantly categorize incoming messages as **Urgent 🚨** (e.g., medical emergencies, flood relief) or **Standard 📅** (e.g., clothing donations, volunteer inquiries).
* **Volunteer Assistant Chatbot:** An interactive chat interface with session memory that provides instant answers regarding donation guidelines, volunteer drives, and organizational initiatives.

## 🛠️ Tech Stack
* **Framework:** [Streamlit](https://streamlit.io/)
* **Machine Learning:** `scikit-learn` 
* **Language:** Python 

## 🚀 How to Run Locally
1. Clone the repository:
   ```bash
   git clone [https://github.com/pranayvaranasi/NayePankh-Volunteer-Crisis-AI-Assistant.git](https://github.com/pranayvaranasi/NayePankh-Volunteer-Crisis-AI-Assistant.git)

```

2. Navigate to the project directory:
```bash
cd NayePankh-Volunteer-Crisis-AI-Assistant

```


3. Install the dependencies:
```bash
pip install -r requirements.txt

```


4. Run the application:
```bash
streamlit run app.py

```



## 🌐 Live Demo

The application is deployed live and is accessible without installation.
👉 https://nayepankh-volunteer-crisis-ai-assistant.streamlit.app/

