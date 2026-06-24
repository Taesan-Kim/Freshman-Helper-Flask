# Freshman-Helper-Flask 🎓

![Framework: Flask](https://img.shields.io/badge/Framework-Flask-black?logo=flask)
![Language: Python](https://img.shields.io/badge/Language-Python-blue.svg)
![Award: 1st Place Gold Medal](https://img.shields.io/badge/Award-1st_Place_Gold_Medal-gold.svg)

**Freshman-Helper-Flask** is a full-stack web application designed to help university freshmen quickly and successfully adapt to campus life. By combining a personalized recommendation algorithm with vibrant community features, it provides fragmented on-campus information through a single, unified hub.

## 🏆 Project Achievements
- **2023 Fall Handong Undergraduate Software Engineering Competition**
- **1st Place Gold Medal:** Recognized for excellence in user-centric logic implementation and highly efficient architectural design.

## 💡 Core Features
### 1. Personalized Curation Algorithm
* **Personality-Based Recommendation:** An interactive survey system designed to analyze freshmen's interests, personalities, and academic goals.
* **Academic Society & Club Matching:** Provides customized results by filtering and recommending the most suitable on-campus academic groups and clubs based on the survey data.

### 2. Campus Review Aggregation
* **Cafeteria & Dining Reviews:** A dedicated bulletin board for evaluating menus and sharing dining experiences for each on-campus facility.
* **Activity Review Community:** Supports freshmen in their decision-making by collecting and sharing authentic reviews from senior students who have actively participated in various academic societies and clubs.

### 3. Media & Information Hub
* **Official Channel Integration:** Provides direct shortcut links to major announcements on the official Handong Global University website.
* **Media Embedding:** Delivers an intuitive UI/UX by embedding on-campus promotional and guide videos directly into the platform using YouTube `<iframe>`.

## 🛠 Tech Stack
- **Backend:** Python 3.11, Flask
- **Frontend:** HTML5, CSS3, Vanilla JavaScript
- **Database:** CSV-based data handling
- **Deployment & Version Control:** Git, GitHub

## 🚀 How to Run Locally
- **Execute application01.py**
- **Open your web browser and navigate to http://127.0.0.1:5000 to access the website.**

## 👤 Author

**Taesan Levin Kim**

- Dept. of Mechanical and Control Engineering, Handong Global University
- **Portfolio:** [taesankim.netlify.app](https://taesankim.netlify.app)
- **GitHub:** [github.com/Taesan-kim](https://github.com/Taesan-Kim)
- **Contact:** [taesan5435@gmail.com](mailto:taesan5435@gmail.com)


## 📂 Project Structure
```text
Freshman-Helper-Flask/
├── application01.py       # Application entry point & Routing
├── static/                # CSS, JavaScript, and Image files
│   ├── css/
│   ├── js/
│   └── images/
├── templates/             # HTML files (Jinja2)
│   ├── index.html
│   ├── survey.html
│   └── reviews.html
├── database.csv           # Local data storage for surveys and reviews
├── __pycache__/           # Compiled Python files
└── README.md
