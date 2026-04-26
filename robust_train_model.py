import os
import json
import pandas as pd
import numpy as np
from glob import glob
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import matplotlib.pyplot as plt

def load_data(directory, label):
    """Loads JSON trajectory files from a specified directory."""
    print(f'Loading {label} data from {directory}...')
    trajectories = []
    files = glob(os.path.join(directory, '*.json'))
    for file_path in files:
        with open(file_path, 'r') as f:
            try:
                data = json.load(f)
                metadata = data.get('metadata', {})
                events = data.get('events', [])
                if len(events) < 5:
                    continue
                df = pd.DataFrame(events)
                df['filename'] = os.path.basename(file_path)
                df['true_label'] = label
                df['device_width'] = metadata.get('device_width', 1920)
                df['device_height'] = metadata.get('device_height', 1080)
                trajectories.append(df)
            except Exception as e:
                print(f'Error loading {file_path}: {e}')
    return trajectories

def clean_trajectory(df):
    """Cleans and normalizes trajectory data."""
    df = df.loc[(df['x'].shift() != df['x']) | (df['y'].shift() != df['y'])].copy()
    df['x_norm'] = df['x'] / df['device_width'].replace(0, 1)
    df['y_norm'] = df['y'] / df['device_height'].replace(0, 1)
    df['dt'] = df['t'].diff().fillna(0)
    df['dx'] = df['x_norm'].diff().fillna(0)
    df['dy'] = df['y_norm'].diff().fillna(0)
    df['dist'] = np.sqrt(df['dx'] ** 2 + df['dy'] ** 2)
    df['velocity'] = df['dist'] / (df['dt'] + 1e-05)
    df = df[df['velocity'] < 10.0].copy()
    return df

def extract_features(df):
    """Extracts high-level biometric features from a cleaned trajectory."""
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
    return {'total_time_ms': total_time, 'mean_velocity': mean_vel, 'max_velocity': max_vel, 'std_velocity': std_vel, 'mean_acceleration': mean_acc, 'max_acceleration': max_acc, 'std_acceleration': std_acc, 'total_distance': total_dist, 'straightness': straightness, 'jitter': jitter, 'pause_ratio': pause_ratio, 'points_extracted': len(df), 'label': df['true_label'].iloc[0]}

def main():
    base_dir = 'd:\\CLG\\SEM 6\\CLG\\MLCS\\Mouse Movement Biometrics for Bot vs. Human Detection'
    bot_dir = os.path.join(base_dir, 'dataset', 'bot')
    human_dir = os.path.join(base_dir, 'dataset', 'human')
    bot_raw = load_data(bot_dir, 'bot')
    human_raw = load_data(human_dir, 'human')
    print(f'Loaded {len(bot_raw)} bot and {len(human_raw)} human trajectories.')
    all_raw = bot_raw + human_raw
    if not all_raw:
        print('No data found to process!')
        return
    print('Cleaning data and extracting features...')
    dataset = []
    for df in all_raw:
        cleaned = clean_trajectory(df)
        features = extract_features(cleaned)
        if features:
            dataset.append(features)
    feature_df = pd.DataFrame(dataset)
    print('\nClass Distribution:')
    print(feature_df['label'].value_counts())
    X = feature_df.drop(columns=['label', 'points_extracted'])
    y = (feature_df['label'] == 'bot').astype(int)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    print('\nTraining Random Forest model...')
    model = RandomForestClassifier(n_estimators=200, max_depth=10, random_state=42, class_weight='balanced')
    model.fit(X_train_scaled, y_train)
    y_pred = model.predict(X_test_scaled)
    acc = accuracy_score(y_test, y_pred)
    print(f'\nModel Accuracy: {acc * 100:.2f}%')
    print('\nClassification Report:')
    print(classification_report(y_test, y_pred, target_names=['Human (0)', 'Bot (1)']))
    print('\nConfusion Matrix:')
    print(confusion_matrix(y_test, y_pred))
    model_dir = os.path.join(base_dir, 'saved_models')
    os.makedirs(model_dir, exist_ok=True)
    joblib.dump(model, os.path.join(model_dir, 'rf_biometric_model.pkl'))
    joblib.dump(scaler, os.path.join(model_dir, 'feature_scaler.pkl'))
    with open(os.path.join(model_dir, 'feature_names.json'), 'w') as f:
        json.dump(list(X.columns), f)
    print(f'\nSUCCESS! Model and Scaler have been successfully saved to: {model_dir}')
    print('You can load them directly into your web backend using joblib.load()')
if __name__ == '__main__':
    main()