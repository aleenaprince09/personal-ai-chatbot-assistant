# 🤖 Personal AI Chatbot / Assistant

A predefined input-based Personal AI Chatbot/Assistant developed using **Flask** and **SQLite**. This project demonstrates structured conversation flows without AI integration.

---

## 📌 Project Overview

This project is a rule-based chatbot that retrieves patient information from a SQLite database using predefined user queries. It is designed to demonstrate structured conversation flows without AI integration.

---

## ✨ Features

- Search patients using Patient ID
- Rule-based chatbot
- View appointment history
- Upcoming appointment reminders
- Medicine refill reminders
- View allergies
- View patient vitals
- Display diagnosis information

---

## 🛠 Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS

---

## 📂 Project Structure

```
personal-ai-chatbot-assistant/
│
├── static/
│   └── style.css
├── templates/
│   ├── index.html
│   ├── patient.html
│   ├── date_search.html
│   ├── upcoming.html
│   └── refills.html
├── database.py
├── date_filters.py
├── hospital.db
├── server.py
├── README.md
├── LICENSE
└── .gitignore
```

---

## 🚀 How to Run

1. Clone the repository:

```bash
git clone https://github.com/aleenaprince09/personal-ai-chatbot-assistant.git
```

2. Install Flask:

```bash
pip install flask
```

3. Run the application:

```bash
python server.py
```

4. Open your browser and visit:

```
http://127.0.0.1:5000
```

---

## 💡 Future Enhancements

- Integrate AI using OpenAI API
- Voice-based interaction
- Natural language understanding
- User authentication
- Analytics dashboard

---

## 👩‍💻 Author

**Aleena Prince**

GitHub: https://github.com/aleenaprince09

---

## 📜 License

This project is licensed under the MIT License.
