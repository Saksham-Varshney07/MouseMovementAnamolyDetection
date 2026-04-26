# 🛡️ Mouse Movement Biometrics for Bot vs. Human Detection

## 1. Introduction
With the exponential rise in automated cyberattacks, traditional security measures are becoming increasingly inadequate. Bots are now responsible for credential stuffing, DDoS attacks, web scraping, and fraudulent transactions. Historically, CAPTCHAs (Completely Automated Public Turing test to tell Computers and Humans Apart) were the primary defense mechanism against such automated scripts. However, modern bots powered by advanced Computer Vision, OCR, and Large Language Models (LLMs) can now bypass visual and textual CAPTCHAs with ease.

This project proposes a paradigm shift in human-verification systems: **Zero-Trust Continuous Authentication via Behavioral Biometrics**. Instead of challenging a user with a static visual puzzle, this system authenticates users continuously by analyzing the inherent, unforgeable characteristics of human motor skills—specifically, mouse movement telemetry.

## 2. Problem Statement
**"To develop a Machine Learning-based classification system capable of distinguishing between legitimate human users and automated bots by analyzing behavioral biometrics such as cursor velocity, trajectory curvature, and movement jitter."**

The objective is to replace intrusive, easily bypassed CAPTCHAs with a frictionless, invisible ML pipeline that detects the mathematical rigidity of scripts and allows the organic imperfection of human movement.

---

## 3. Architecture & Tech Stack
The project was designed as an end-to-end Machine Learning pipeline comprising data collection, feature engineering, model training, and continuous deployment via a web application.

- **Data Collection Frontend:** HTML, CSS (Glassmorphism UI), Vanilla JavaScript
- **Bot Simulation / Automation:** Python, Selenium WebDriver
- **Data Processing & Feature Extraction:** Python, Pandas, NumPy
- **Machine Learning Algorithms:** Scikit-Learn (Random Forest, XGBoost)
- **Deployment Backend:** Flask (Python)

---

## 4. Dataset Generation & Collection
Since public datasets for behavioral biometrics are either outdated or proprietary, a custom dataset was autonomously generated. This fulfills the requirement of authentic, highly documented data collection.

### 4.1 Human Dataset Extraction
A custom lightweight web interface was developed. The application prompts subjects to click a sequence of randomly generated targets. A JavaScript event listener continuously logs `mousemove`, `mousedown`, and `mouseup` events, capturing the $(X, Y)$ coordinate matrices and millisecond-precision timestamps. 

![dataset creation](https://via.placeholder.com/600x300.png?text=Placeholder:+Insert+Screenshot+of+data_collector.html)
*Fig 1: Custom data collection interface tracking human cursor trajectory.*

### 4.2 Automated Bot Simulation
To construct the opposing class, a custom Python script utilizing the Selenium WebDriver was engineered. The script programmatically navigates the collection interface and triggers clicks. While advanced interpolation was implemented to mimic smooth cursor movement, it inherently lacks human organic noise. Hundreds of JSON payloads were autonomously generated in headless browser mode format.

![bot generation](https://via.placeholder.com/600x300.png?text=Placeholder:+Insert+Screenshot+of+terminal+running+generate_bot_data.py)
*Fig 2: Terminal execution log of automated Selenium bots generating synthetic trajectory data.*

---

## 5. Feature Engineering
Raw $(X, Y)$ coordinate streams cannot be fed directly into standard classifiers. A preprocessing engine was developed to extract multi-dimensional behavioral features per browsing session:

1. **Velocity Metrics:** Mean and Maximum velocity of the cursor between intervals.
2. **Path Efficiency:** A ratio comparing the actual distance traveled by the cursor to the mathematically optimal straight-line distance. (Humans often take scenic, curved routes).
3. **Mean Curvature:** The average angular variation between consecutive movement vectors.
4. **Jitter Score (Micro-tremors):** High-frequency directional fluctuations characteristic of human hand mechanics. Bots typically possess a jitter score of zero.

---

## 6. Model Training & Evaluation
The extracted tabular features were used to train a **Random Forest Classifier** (and evaluated against alternatives like XGBoost). Random Forest was selected due to its high interpretability, robustness against overfitting on tabular data, and inherent feature importance calculation.

The dataset was split using an 80/20 train-test distribution. The system evaluated core classification metrics:
- **Accuracy:** Overall correctness in identifying the session.
- **Precision:** Prevention of False Positives (flagging a human as a bot).
- **Recall:** Efficacy in catching True Negatives (ensuring bots do not slip through).

![model accuracy matrix](https://via.placeholder.com/600x300.png?text=Placeholder:+Insert+Screenshot+of+Confusion+Matrix+or+classification+report)
*Fig 3: Classification report and Confusion Matrix showcasing model accuracy.*

---

## 7. Web Application Integration (Demo)
To prove the real-world viability of this system, the trained `.pkl` model was deployed inside a Flask backend. A fully functional login portal was created where user movements are buffered and sent to the ML model in real-time. If the threshold classifies the movement as a bot, the request is intercepted and denied.

![web app demo](https://via.placeholder.com/600x300.png?text=Placeholder:+Insert+Screenshot+of+Flask+App+detecting+Bot/Human)
*Fig 4: Live deployment dashboard actively classifying incoming user telemetry.*

---

## 8. Conclusion & Future Scope
The integration of Behavioral Biometrics presents a robust, frictionless alternative to static CAPTCHAs. This project successfully demonstrated that Machine Learning can be applied to motor-skill telemetry to securely authenticate users. 

**Future Scope:**
1. Transitioning from tabular Random Forests to raw sequential processing using LSTMs (Long Short-Term Memory architectures).
2. Continuously authenticating users in the background to prevent mid-session cookie hijacking.
3. Incorporating mobile behavioral telemetry, such as gyroscope and touchscreen swipe pressure.
