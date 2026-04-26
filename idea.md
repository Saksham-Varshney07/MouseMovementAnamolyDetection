
## 🖱️ Mouse Movement Biometrics for Bot vs. Human Detection (Anti-CAPTCHA)

### 🧠 The Core Concept

Human mouse movement is **inherently noisy and organic**. We overshoot targets, curve around objects, pause, jitter. Bots either:
- Move in **perfect straight lines** (linear interpolation)
- Use **scripted Bézier curves** (slightly better bots, but still too smooth)
- Have **zero hesitation time** before clicking

A trained ML model can learn these behavioral fingerprints and classify any session as `human` or `bot` with high accuracy.

---

### 📐 What Features You'll Extract

From raw `(x, y, timestamp)` mouse events, you compute:

| Feature | What it captures |
|---|---|
| **Velocity** | Speed of movement between consecutive points |
| **Acceleration** | Change in speed (humans decelerate near targets) |
| **Curvature** | How "curved" the path is (bots = 0 curvature) |
| **Jitter** | Small random direction changes (very human) |
| **Idle time** | Pauses between movements |
| **Click reaction time** | Time from last move to click event |
| **Angular velocity** | How sharply direction changes |
| **Path efficiency** | Actual distance / straight-line distance |

---

### 🏗️ System Architecture

```
[Data Collection Phase]
   ├── Human data: HTML/JS webpage logger → JSON files
   └── Bot data: Selenium/Playwright scripts → JSON files

[Preprocessing Phase]
   ├── Parse JSON → extract features per session
   ├── Normalize / handle variable-length sequences
   └── Label: 0 = human, 1 = bot

[Model Training Phase]
   ├── Approach A: Feature-based → Random Forest / XGBoost
   └── Approach B: Image-based → CNN on trajectory heatmaps

[Evaluation]
   ├── Accuracy, Precision, Recall, F1
   └── ROC-AUC curve

[Demo]
   └── Live webpage where it classifies you in real-time
```

---

### 📦 Dataset Collection Plan

**Human Data:**
- Build a task page (e.g., "click the button when it appears", "trace between waypoints")
- Each session = one labeled JSON file with all mouse events
- Target: **30–50 human sessions** from classmates (the more the better)

**Bot Data (you generate this yourself!):**
- **Type 1 — Linear bot:** Moves in straight lines using Selenium `ActionChains`
- **Type 2 — Smooth bot:** Uses Bézier curve interpolation (looks more real but still too smooth)
- **Type 3 — Random noise bot:** Adds Gaussian noise to simulate humans (hardest case)
- Target: **50–100 bot sessions** (easy to mass-generate with a script)

Each JSON session looks like:
```json
{
  "label": "human",
  "events": [
    {"x": 512, "y": 300, "t": 1000},
    {"x": 515, "y": 298, "t": 1016},
    ...
  ]
}
```

---

### 🤖 Two ML Approaches (do BOTH for extra marks!)

**Approach A — Classical ML on Engineered Features:**
- Extract the numerical features above per session → one row per session
- Train: Random Forest, SVM, XGBoost
- Simple, interpretable, fast

**Approach B — CNN on Trajectory Images:**
- Render mouse paths as 2D images (white lines on black background)
- Feed into a small CNN (or even ResNet transfer learning)
- Visually stunning, great for demo slides

---

### 🛠️ Tech Stack

| Component | Tool |
|---|---|
| Data collection webpage | HTML + vanilla JS |
| Bot simulation | Python + Selenium or Playwright |
| Feature extraction | Python + NumPy/Pandas |
| Model training | scikit-learn, XGBoost, PyTorch/Keras |
| Visualization | Matplotlib, Seaborn |
| Live demo (optional) | Flask backend + the same HTML page |

---

### 📋 Rubric Alignment

| Rubric Criterion | How this project nails it |
|---|---|
| **Problem Statement (5)** | Crystal clear: bot vs human via behavioral biometrics |
| **Data Collection & Authenticity (5)** | Custom-collected from real humans + self-generated bot data |
| **Preprocessing & Quality (8)** | Feature engineering, normalization, sequence handling |
| **Labeling & Feature Engineering (6)** | 8+ engineered features with strong justification |
| **Documentation (6)** | Clean JSON → CSV pipeline, easy to document |
| **Model Selection (5)** | Two model types with justification |
| **Performance Metrics (6)** | Accuracy, F1, ROC-AUC, confusion matrix |

---

### 🗓️ Suggested Timeline

| Phase | Task | Time |
|---|---|---|
| Week 1 | Build data collection webpage + collect human data | 3–4 days |
| Week 1 | Write Selenium bot scripts, generate bot data | 1–2 days |
| Week 2 | Feature extraction + preprocessing pipeline | 2–3 days |
| Week 2 | Train models (RF + CNN), evaluate | 2–3 days |
| Week 3 | Build live demo + documentation/report | 3–4 days |

---

Want me to **start building the actual code** — beginning with the data collection webpage and the bot simulation scripts? 🚀