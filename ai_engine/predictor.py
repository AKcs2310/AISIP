import json
import time
from pathlib import Path
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

SYS_FILE = Path("../system_engine/system_data.json")
PRED_FILE = Path("../gui/prediction.json")
CSV_FILE = Path("dataset.csv")

rows = []

print("Collecting training data... Press Ctrl+C to stop")

try:
    while True:
        with open(SYS_FILE) as f:
            data = json.load(f)

        cpu = float(data["cpu_usage"])
        mem = float(data["memory_usage"])

        # Simple AI labeling rule
        risk = 1 if cpu > 70 or mem > 7000 else 0

        rows.append({
            "cpu": cpu,
            "memory": mem,
            "risk": risk
        })

        print(f"CPU: {cpu:.2f}% | MEM: {mem:.0f} MB | Risk: {risk}")

        time.sleep(2)

except KeyboardInterrupt:
    print("\nTraining model...")

df = pd.DataFrame(rows)
df.to_csv(CSV_FILE, index=False)

X = df[["cpu", "memory"]]
y = df["risk"]

model = RandomForestClassifier(n_estimators=100)
model.fit(X, y)

print("Model trained!")

latest = X.iloc[-1].values.reshape(1, -1)
prediction = int(model.predict(latest)[0])

with open(PRED_FILE, "w") as f:
    json.dump({"risk": prediction}, f)

print("Prediction for current system:", prediction)
