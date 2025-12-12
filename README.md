
---

# 🖐️ Rock-Paper-Scissors Hand Tracker


A **real-time Rock-Paper-Scissors game** powered by **Python, OpenCV, and MediaPipe Hands**. Play the classic game using **hand gestures in front of your webcam**, with instant gesture recognition, AI opponent, live scoring, and interactive visuals.

---

## 🚀 Features

* **Real-Time Hand Tracking**
  Tracks your hand landmarks in real-time using **MediaPipe Hands**.

* **Gesture Recognition**
  Recognizes **Rock (fist)**, **Paper (open hand)**, and **Scissors (index + middle fingers)**.



---

## 🖼️ Screenshots

**Hand detection with gesture recognition**
![Hand Detection](https://via.placeholder.com/640x480?text=Hand+Detected+Rock)

**Live gameplay with AI opponent**
![Gameplay](https://via.placeholder.com/640x480?text=Player+Rock+vs+AI+Scissors)

**Scoreboard and round winner**
![Scoreboard](https://via.placeholder.com/640x480?text=Player+Wins)

*(Replace these placeholders with your actual screenshots for best results.)*

---

## 💻 Installation

1. Clone the repository:

```bash
git clone https://github.com/yourusername/rps-hand-tracker.git
cd rps-hand-tracker
```

2. Create a virtual environment (optional but recommended):

```bash
python -m venv venv
source venv/bin/activate   # Linux/macOS
venv\Scripts\activate      # Windows
```

3. Install required packages:

```bash
pip install opencv-python mediapipe
```

---

## 📝 Usage

1. Run the Python script:

```bash
python rps_hand_tracker.py
```

2. Allow access to your webcam.
3. Show your hand gestures:

| Gesture  | Fingers Up     |
| -------- | -------------- |
| Rock     | Fist           |
| Paper    | All fingers    |
| Scissors | Index + Middle |

4. Watch the **AI opponent** play against you.
5. See the **winner and live scores** displayed on screen.
6. Press **ESC** to exit the game.

---

## ⚡ How It Works

* Captures webcam feed using **OpenCV**.
* Detects **hand landmarks** using **MediaPipe Hands**.
* Classifies gestures based on **finger positions**.
* Randomly generates **AI gestures**.
* Determines the **winner** and updates the **scoreboard** in real-time.

---

## 🛠️ Tech Stack

* Python 3
* [OpenCV](https://opencv.org/) – real-time video processing
* [MediaPipe Hands](https://mediapipe.dev/) – hand tracking and landmarks
* Random module – AI gesture generation

---

## 🌟 Future Enhancements

* Add **sound effects** for wins/losses.
* Add **animations** for gestures and round results.
* Integrate with **Spline or 3D robot models** for interactive response.
* Extend to **multi-player mode** or **networked gameplay**.
* Use **AI prediction** for smarter AI opponent.

---

## 📂 File Structure

```
rps-hand-tracker/
│── rps_hand_tracker.py     # Main Python script
│── README.md               # Project README
│── screenshots/            # Add your screenshots here
│── requirements.txt        # Optional: pip freeze output
```

---

## 📌 License

This project is **open-source** under the MIT License.


Do you want me to make that fully **visual, GIF+image rich README** next?
