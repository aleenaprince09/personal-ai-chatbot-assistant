# 🤖 Personal AI Chatbot / Assistant

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Flask](https://img.shields.io/badge/Flask-Framework-black)
![SQLite](https://img.shields.io/badge/SQLite-Database-blue)
![HTML5](https://img.shields.io/badge/HTML5-orange)
![CSS3](https://img.shields.io/badge/CSS3-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)

A predefined input-based **Personal AI Chatbot/Assistant** developed using **Flask** and **SQLite**. This project demonstrates structured conversation flows for retrieving patient information without AI integration.

---

# 📑 Table of Contents

- [Project Overview](#-project-overview)
- [Features](#-features)
- [Technologies Used](#-technologies-used)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
- [Installation](#-installation)
- [How to Run](#-how-to-run)
- [Sample Chat Queries](#-sample-chat-queries)
- [Screenshots](#-screenshots)
- [Future Enhancements](#-future-enhancements)
- [Project Status](#-project-status)
- [Author](#-author)
- [License](#-license)

---

# 📌 Project Overview

This project is a **rule-based chatbot** built using **Flask** and **SQLite**.

Instead of AI-generated responses, the chatbot understands predefined user queries and retrieves patient information stored in the database.

The project was developed to demonstrate structured chatbot conversations, patient record retrieval, and database integration using Python and Flask.

Users can:

- Search patients using Patient ID
- View patient details
- Check appointment history
- View upcoming appointments
- Check medicine refill reminders
- View allergies
- View diagnosis information
- Display patient vitals

---

# ✨ Features

- 🔍 Search patients using Patient ID
- 🤖 Rule-based chatbot
- 📅 Appointment history
- ⏰ Upcoming appointment reminders
- 💊 Medicine refill reminders
- ❤️ Patient vitals
- ⚠️ Allergy information
- 🩺 Diagnosis details
- 💾 SQLite database integration
- 🌐 Flask web application
- 🎨 Clean HTML/CSS user interface

---

# 🛠 Technologies Used

- Python
- Flask
- SQLite
- HTML5
- CSS3

---

# 📂 Project Structure

```text
personal-ai-chatbot-assistant/
│
├── static/
│   └── style.css
│
├── templates/
│   ├── index.html
│   ├── patient.html
│   ├── date_search.html
│   ├── upcoming.html
│   └── refills.html
│
├── screenshots/
│   ├── home.png
│   ├── patient.png
│   ├── chat.png
│   ├── appointments.png
│   ├── upcoming_appointments.png
│   └── refills.png
│
├── database.py
├── date_filters.py
├── hospital.db
├── server.py
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

---

# 🚀 Getting Started

Clone the repository and install the required dependencies.

---

# 💻 Installation

Clone the repository

```bash
git clone https://github.com/aleenaprince09/personal-ai-chatbot-assistant.git
```

Move into the project directory

```bash
cd personal-ai-chatbot-assistant
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ How to Run

Run the application

```bash
python server.py
```

Open your browser

```
http://127.0.0.1:5000
```

---

# 💬 Sample Chat Queries

Try asking the chatbot questions like:

```
Show patient P1001
```

```
Show allergies
```

```
Show vitals
```

```
Show diagnosis
```

```
Show appointment history
```

```
Upcoming appointments
```

```
Medicine refill reminders
```

---

# 📸 Screenshots

## 🏠 Home Page

![Home](screenshots/home.png)

---

## 👤 Patient Details

![Patient](screenshots/patient.png)

---

## 💬 Chat Interface

![Chat](screenshots/chat.png)

---

## 📅 Appointment History

![Appointments](screenshots/appointments.png)

---

## ⏰ Upcoming Appointments

![Upcoming](screenshots/upcoming_appointments.png)

---

## 💊 Medicine Refill

![Refill](screenshots/refills.png)

---

# 💡 Future Enhancements

- Integrate AI using the OpenAI API
- Voice-based chatbot
- Natural language understanding
- Medical report summarization
- Appointment booking assistant
- User authentication
- Responsive mobile interface
- Analytics dashboard
- Multi-language support

---

# 📋 Project Status

| Feature | Status |
|----------|--------|
| Patient Search | ✅ Completed |
| Rule-based Chatbot | ✅ Completed |
| SQLite Integration | ✅ Completed |
| Appointment History | ✅ Completed |
| Medicine Refill | ✅ Completed |
| Upcoming Appointments | ✅ Completed |
| AI Integration | ⏳ Planned |
| Voice Support | ⏳ Planned |

---


# 🤝 Contributing

Contributions are what make the open source community such an amazing place to learn, inspire, and create. Any contributions you make are greatly appreciated.

If you have a suggestion that would make this better, please fork the repo and create a pull request. You can also simply open an issue with the tag "enhancement".

1. Fork the repository.
2. Create a new branch.

```
git checkout -b feature/AmazingFeature
```

3. Commit your changes.

```
git commit -m "Add Amazing Feature"
```

4. Push to your branch.

```
git push origin feature/AmazingFeature
```

5. Open a Pull Request.

---

# 👩‍💻 Author

**Aleena Prince**

GitHub:
https://github.com/aleenaprince09

---

# 📜 License

This project is licensed under the MIT License.

---

## 📞 Contact

**Aleena Prince**

💻 GitHub: https://github.com/aleenaprince09

💼 LinkedIn: https://www.linkedin.com/in/your-linkedin-profile/

Project Repository:
https://github.com/aleenaprince09/personal-ai-chatbot-assistant
