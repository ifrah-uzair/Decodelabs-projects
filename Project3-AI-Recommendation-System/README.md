# 🎓 Smart AI Course Recommendation System

A desktop-based AI Recommendation System developed using **Python**, **Tkinter**, and **Pandas**.

This application recommends suitable courses based on user preferences using a **rule-based similarity scoring approach**. The system analyzes user choices and provides the top matching courses with their similarity scores.

---

## 📌 Project Overview

The Smart AI Course Recommendation System allows users to select their learning preferences:

- Course Category
- Skill Level
- Course Duration
- Price Preference

Based on these inputs, the system compares user preferences with available courses and recommends the **Top 5 most relevant courses**.

---

## ✨ Features

- Interactive Tkinter-based graphical user interface
- User preference-based recommendations
- Rule-based similarity matching algorithm
- Top 5 course recommendations
- Match score calculation
- Course rating display
- Input validation
- Clear and Exit functionality
- Organized modular project structure

---

## 🛠 Technologies Used

- **Python 3**
- **Tkinter** (GUI Development)
- **Pandas** (Dataset Handling)

---

## 📂 Project Structure

```text
Project3-AI-Recommendation-System/
│
├── data/
│   └── courses.csv
│
├── screenshots/
│   ├── home.png
│   ├── user-input.png
│   └── recommendation-results.png
│
├── src/
│   ├── __init__.py
│   ├── dataset.py
│   ├── similarity.py
│   ├── recommender.py
│   └── gui.py
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🚀 Installation & Setup

### Clone Repository

```bash
git clone https://github.com/ifrah-uzair/Decodelabs-projects.git
```

### Navigate to Project Folder

```bash
cd Project3-AI-Recommendation-System
```

### Install Required Libraries

```bash
pip install -r requirements.txt
```

### Run Application

```bash
python main.py
```

---

## 🖼 Screenshots

### Home Screen

![Home Screen](screenshots/home.png)

---

### User Preferences

![User Input](screenshots/user-input.png)

---

### Recommendation Results

![Recommendation Results](screenshots/recommendation-results.png)

---

## 🧠 Recommendation Logic

The system uses a similarity scoring method to compare user preferences with available courses.

The recommendation score is calculated using:

- Category matching
- Level matching
- Duration matching
- Language preference
- Price preference
- Course rating

Courses with the highest similarity scores are displayed as final recommendations.

---

## 🔮 Future Improvements

Possible improvements:

- Machine Learning-based recommendation model
- User profiles and recommendation history
- Database integration
- Advanced filtering options
- Personalized learning paths

---

## 👩‍💻 Author

**Ifrah Uzair**

BS Software Engineering Student

GitHub:
https://github.com/ifrah-uzair