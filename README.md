# 🎓 Rowan Academic Advisor Chatbot

An AI-powered academic advising chatbot designed for Rowan University graduate students. This application helps users with course selection, major requirements, academic planning, and graduation timelines.

---

## 🚀 Features

* 💬 Interactive chatbot UI built with React
* 🎓 Specialized academic advising for Rowan University
* 📚 Course selection and major requirement guidance
* 🗓️ Academic planning and graduation timeline help
* ⚡ Real-time responses powered by Google Gemini API
* 🔗 Full-stack architecture (React + Flask)

---

## 🛠️ Tech Stack

**Frontend**

* React (via CDN)
* Tailwind CSS
* JavaScript (no build tools required)

**Backend**

* Python
* Flask
* Flask-CORS

**API**

* Google Gemini API

---

## 📁 Project Structure

```
project-folder/
│── index.html      # Main HTML file
│── app.js          # React chatbot frontend
│── server.py       # Flask backend API
│── .env            # Environment variables (API key)
```

---

## ⚙️ Setup & Installation

### 1. Clone the repository

```
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```

---

### 2. Set up environment variables

Create a `.env` file in the root directory:

```
GEMINI_API_KEY=your_api_key_here
```

---

### 3. Install backend dependencies

```
pip install flask flask-cors requests python-dotenv
```

---

### 4. Run the backend server

```
python server.py
```

Server will run on:

```
http://localhost:5000
```

---

### 5. Run the frontend

Just open `index.html` in your browser.

(No build step required)

---

## 🔄 How It Works

1. User types a message in the React chatbot UI
2. Frontend sends conversation history to Flask backend (`/api/chat`)
3. Backend forwards request to Google Gemini API
4. Gemini generates a response
5. Response is sent back and displayed in the UI

---

## 🧠 Example Use Cases

* "What courses should I take next semester?"
* "What are the requirements for my major?"
* "Help me plan my graduation timeline"
* "Explain thesis vs project track"

---

## ⚠️ Notes

* Make sure your backend server is running before using the chatbot
* Requires a valid Google Gemini API key
* Designed specifically for Rowan University graduate advising context

---

## 📌 Future Improvements

* Add authentication (student login)
* Save chat history
* Deploy to cloud (Render, Vercel, etc.)
* Improve UI/UX design
* Add real university data integration

---
