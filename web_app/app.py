from flask import Flask, request, jsonify, render_template
import os
import time
import pandas as pd
import numpy as np
import joblib
app = Flask(__name__)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_DIR = os.path.join(BASE_DIR, 'saved_models')
try:
    model = joblib.load(os.path.join(MODEL_DIR, 'rf_biometric_model.pkl'))
    scaler = joblib.load(os.path.join(MODEL_DIR, 'feature_scaler.pkl'))
    print('Model and Scaler loaded successfully!')
except Exception as e:
    print(f'Error loading models: {e}')
    model = None
    scaler = None

def clean_trajectory(df, device_width, device_height):
    df = df.loc[(df['x'].shift() != df['x']) | (df['y'].shift() != df['y'])].copy()
    df['x_norm'] = df['x'] / max(device_width, 1)
    df['y_norm'] = df['y'] / max(device_height, 1)
    df['dt'] = df['t'].diff().fillna(0)
    df['dx'] = df['x_norm'].diff().fillna(0)
    df['dy'] = df['y_norm'].diff().fillna(0)
    df['dist'] = np.sqrt(df['dx'] ** 2 + df['dy'] ** 2)
    df['velocity'] = df['dist'] / (df['dt'] + 1e-05)
    df = df[df['velocity'] < 10.0].copy()
    return df

def extract_features(df):
    if len(df) < 5:
        return None
    total_time = df['t'].max() - df['t'].min()
    if total_time <= 0:
        return None
    mean_vel = df['velocity'].mean()
    max_vel = df['velocity'].max()
    std_vel = df['velocity'].std()
    df['dv'] = df['velocity'].diff().fillna(0)
    df['accel'] = df['dv'] / (df['dt'] + 1e-05)
    mean_acc = df['accel'].mean()
    max_acc = df['accel'].max()
    std_acc = df['accel'].std()
    total_dist = df['dist'].sum()
    displacement = np.sqrt((df['x_norm'].iloc[-1] - df['x_norm'].iloc[0]) ** 2 + (df['y_norm'].iloc[-1] - df['y_norm'].iloc[0]) ** 2)
    straightness = displacement / (total_dist + 1e-05)
    jitter = df['dist'].std()
    idle_time = df.loc[df['dist'] == 0, 'dt'].sum()
    pause_ratio = idle_time / (total_time + 1e-05)
    return {'total_time_ms': total_time, 'mean_velocity': mean_vel, 'max_velocity': max_vel, 'std_velocity': std_vel, 'mean_acceleration': mean_acc, 'max_acceleration': max_acc, 'std_acceleration': std_acc, 'total_distance': total_dist, 'straightness': straightness, 'jitter': jitter, 'pause_ratio': pause_ratio}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if model is None or scaler is None:
        return (jsonify({'error': 'Model not loaded on server.'}), 500)
    data = request.json
    events = data.get('events', [])
    metadata = data.get('metadata', {})
    if len(events) < 5:
        return (jsonify({'error': 'Not enough data points collected.'}), 400)
    df = pd.DataFrame(events)
    device_width = metadata.get('device_width', 1920)
    device_height = metadata.get('device_height', 1080)
    try:
        cleaned_df = clean_trajectory(df, device_width, device_height)
        features = extract_features(cleaned_df)
        if not features:
            return (jsonify({'error': 'Could not extract features from the movement.'}), 400)
        feature_vector = pd.DataFrame([features])
        scaled_features = scaler.transform(feature_vector)
        prediction = model.predict(scaled_features)[0]
        is_bot = bool(prediction == 1)
        probs = model.predict_proba(scaled_features)[0]
        human_prob = probs[0]
        bot_prob = probs[1]
        return jsonify({'is_bot': is_bot, 'human_probability': human_prob, 'bot_probability': bot_prob})
    except Exception as e:
        import traceback
        traceback.print_exc()
        return (jsonify({'error': str(e)}), 500)
if __name__ == '__main__':
    app.run(debug=True, port=5000)