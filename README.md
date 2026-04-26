# 🖱️ Mouse Movement Biometrics for Bot vs. Human Detection

An invisible, behavioral biometric authentication system that distinguishes between humans and automated bots using Machine Learning.

## 🚀 Overview
This project addresses the vulnerability of traditional CAPTCHAs to modern AI-driven bots. Instead of a visual puzzle, it uses **Behavioral Biometrics** to monitor how a user interacts with a page. By analyzing the organic noise of human motor skills (jitter, curvature, velocity) against the mathematical rigidity of scripted bots, the system provides a seamless and secure "Zero-Trust" authentication layer.

## 🛠️ Tech Stack
- **Frontend:** HTML5, CSS (Glassmorphism), Vanilla JavaScript (Telemetry Recording)
- **Bot Simulation:** Python, Selenium WebDriver (Synthetic Data Generation)
- **ML Pipeline:** Python, Pandas, Scikit-Learn
- **Model:** Random Forest Classifier / XGBoost
- **Web App:** Flask (Live Deployment & Real-time Classification)

## 📊 How it Works
1. **Data Collection**: Users interact with a target-click interface. JavaScript records $(x, y, t)$ telemetry.
2. **Bot Generation**: A Selenium script simulates automated browsing across the same interface.
3. **Feature Engineering**: Raw coordinates are transformed into behavioral features:
   - **Average Velocity**: Speed of travel.
   - **Path Efficiency**: Ratio of optimal distance vs actual distance.
   - **Mean Curvature**: Degree of organic "arc" in movement.
   - **Jitter Score**: High-frequency directional noise.
4. **Classification**: A Random Forest model classifies the session as `Human` or `Bot`.

## 📂 Project Structure
- `data_collector.html`: The UI for harvesting human biometric data.
- `generate_bot_data.py`: Automation script to generate the Class 'Bot' dataset.
- `preprocess.py`: Extracts mathematical features from raw JSON logs.
- `robust_train_model.py`: Trains the ML classifier and exports `mouse_model.pkl`.
- `web_app/`: A live Flask application demonstrating real-time detection.
- `dataset/`: (Local) Contains the raw JSON trajectory payloads.

## 🏁 Quick Start
1. **Gather Data**: Open `data_collector.html` and complete a few runs.
2. **Generate Bot Data**: 
   ```bash
   python generate_bot_data.py
   ```
3. **Train Model**:
   ```bash
   python preprocess.py
   python robust_train_model.py
   ```
4. **Launch Demo**:
   ```bash
   cd web_app
   python app.py
   ```

## 📜 Report
A detailed project report including the problem statement, architecture, and evaluation metrics can be found in [Project_Report.md](Project_Report.md).

---
*Developed for the Machine Learning and Cyber Security (MLCS) Laboratory.*
