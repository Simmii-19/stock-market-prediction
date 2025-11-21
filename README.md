# 📈 Stock Market Prediction Web App

A machine learning–powered Flask web application that predicts stock trends, visualizes market data, and provides an interactive chatbot. Includes user authentication, dashboards, and a trained prediction model.

---

## 🚀 Features

### 🔮 Stock Market Prediction  
- Predicts future market movements using a trained ML model (`stock_model.pkl`)  
- Data exploration and training included in Jupyter Notebook (`Stock.ipynb`)  

### 📊 Graph Visualization  
- Clean and interactive stock charts  
- Frontend powered with custom CSS & JavaScript  

### 🤖 Chatbot System  
- Intelligent chatbot (`chatbot_engine_final.py`)  
- Provides market insights and general application help  

### 🔐 User Authentication  
- Secure login and signup pages  
- Data stored in SQLite (`instance/users.db`)  

### 🧪 Testing  
- Automated tests included (`test_app.py`)  

---

## 🗂 Project Structure

Stock-Market-Prediction-Model/
│
├── app.py
├── chatbot_engine_final.py
├── database.py
├── stock_model.pkl
├── requirements.txt
├── README.md
│
├── templates/
│ ├── base.html
│ ├── index.html
│ ├── graph.html
│ ├── table.html
│ ├── chatbot.html
│ ├── signup.html
│ └── settings.html
│
├── static/
│ ├── styles.css
│ ├── chatbot.css
│ ├── index.css
│ ├── signup.css
│ ├── table.css
│ ├── graph.css
│ └── js/
│ ├── table.js
│ └── signup.js
│
├── instance/
│ └── users.db
│
├── notebooks/
│ └── Stock.ipynb
│
└── test_app.py

yaml
Copy code

---

## 🛠 Installation & Setup

### 1️⃣ Clone the Repository  
```bash
git clone https://github.com/YOUR_USERNAME/stock-market-prediction.git
cd stock-market-prediction
2️⃣ Create a Virtual Environment
bash
Copy code
python -m venv venv
3️⃣ Activate Environment
Windows

bash
Copy code
venv\Scripts\activate
Mac/Linux

bash
Copy code
source venv/bin/activate
4️⃣ Install Dependencies
bash
Copy code
pip install -r requirements.txt
5️⃣ Run the Application
bash
Copy code
python app.py
Visit in browser:
➡️ http://127.0.0.1:5000/

🧠 Machine Learning Model
Trained using historical stock market data

Saved as stock_model.pkl

Prediction processing handled in app.py

🗄 Database
SQLite used for authentication

Database file located in instance/users.db

Managed using database.py

🧪 Run Tests
bash
Copy code
pytest test_app.py
📌 Future Improvements
Add live stock API data

Deep Learning model (LSTM) for better accuracy

Deploy to Render / Railway / AWS

Improve chatbot with NLP

✨ Author
Simran (Simmii-19)
GitHub: https://github.com/Simmii-19

