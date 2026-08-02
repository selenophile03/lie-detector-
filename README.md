[![Binder](https://mybinder.org)](https://mybinder.org)

# 🔴 Multi-Stage Behavioral Lie Detector

Welcome to the **Behavioral Lie Detector**! This is an interactive, text-based interrogation game written entirely in Python. It acts like a psychological polygraph machine by monitoring your typing habits and word choices across **10 different pressure-filled questions**.

---

## 🎮 How to Play Right Now (No Installation Required!)

You can play this game directly inside your web browser without downloading or installing anything.

1. Click the **Launch Binder** badge right below:
   [![Binder](https://mybinder.org)](https://mybinder.org)
2. **Wait 1–2 minutes** for the virtual sandbox computer to build your environment.
3. Once the workspace loads, look at the top menu bar and click **File** > **New** > **Terminal**.
4. A dark command terminal box will open. Type this exact command and press **Enter**:
   ```bash
   python lie_detector.py
   ```
5. Answer the questions on the screen and try to beat the machine!

---

## 🧠 How the Code Catches Lies

This program doesn't just read what you type—it observes **how** you type. It calculates a final **Suspicion Score (out of 20)** based on two behavioral patterns:

### 1. The Hesitation Matrix (Timing)
* **The Rule:** Honest answers are usually direct and quick. 
* **The Trap:** If you take longer than **4.0 seconds** to type an answer and press Enter, the script flags a hesitation anomaly and adds **+1 Suspicion Point**.

### 2. Defensive Vocabulary Analysis (NLP)
* **The Rule:** Deceptive individuals often use over-emphasized "guilt phrases" to sound more convincing.
* **The Trap:** The script screens every answer for defensive language. If you type phrases like *"honestly"*, *"swear"*, *"trust me"*, or *"i promise"*, it flags a linguistic anomaly and adds **+1 Suspicion Point**.

---

## 🛠️ How to Run It Locally (On Your Own Computer)

If you prefer to run this project inside your own terminal (like VS Code or Command Prompt):

1. Make sure you have [Python 3](https://python.org) installed.
2. Clone or download this repository to your computer.
3. Open your terminal inside the folder and run:
   ```bash
   python lie_detector.py
   ```

---
⭐ *Created as a beginner coding project to learn loops, lists, conditional statements, and time-tracking metrics in Python.*
