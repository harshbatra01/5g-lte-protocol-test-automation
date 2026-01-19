import numpy as np
from sklearn.ensemble import IsolationForest

def detect_anomalies(latencies):
    latencies = np.array(latencies).reshape(-1, 1)
    model = IsolationForest(contamination=0.2, random_state=42)
    predictions = model.fit_predict(latencies)

    anomalies = []
    for idx, pred in enumerate(predictions):
        if pred == -1:
            anomalies.append((idx, latencies[idx][0]))

    return anomalies
