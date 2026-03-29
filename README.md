# 🖐️ AI Virtual Touch Interface

An AI-powered system that enables **touchless interaction on non-touch laptops** using hand gesture recognition.

---

## 🚀 Features
- 🖱️ Cursor control using index finger  
- 👆 Click using pinch gesture (thumb + index)  
- 🎯 Smooth and accurate tracking  
- 📦 Works without any external hardware (no sensors required)  

---

## 🧠 How It Works
This system uses **Computer Vision** to detect hand landmarks via webcam and maps finger movements to screen coordinates.

- MediaPipe → Hand Tracking  
- OpenCV → Image Processing  
- PyAutoGUI → Mouse Control  

---

## 🛠️ Tech Stack
- Python  
- OpenCV  
- MediaPipe  
- PyAutoGUI  
- NumPy  

---

## 📂 Project Structure

AI_Virtual_Touch/
│
├── main.py
├── hand_tracking.py
├── requirements.txt
└── README.md

---

## ▶️ How to Run

pip install -r requirements.txt  
python main.py  

---

## 🎯 Use Gestures

| Gesture | Action |
|--------|--------|
| 👆 Move index finger | Move cursor |
| 🤏 Pinch (thumb + index) | Click |
| ✋ Open hand | Idle |

---

## 🚀 Future Improvements
- Scroll gesture (two fingers)  
- Multi-hand tracking  
- Voice + gesture control  
- Custom ML gesture recognition  

---

## 📸 Demo
(Add your demo video / GIF here)

---

## 💡 Motivation
This project demonstrates how **AI + Computer Vision** can replace traditional hardware interactions and improve accessibility.

---

## 👩‍💻 Author
Gayathri Bhargavi Chinnam