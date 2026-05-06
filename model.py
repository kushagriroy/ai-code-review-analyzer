from sklearn.ensemble import RandomForestClassifier
import joblib


X = [
    [1, 5, 1],
    [2, 10, 2],
    [15, 80, 8],
    [20, 120, 10],
    [3, 15, 2],
    [18, 100, 9]
]

y = [0, 0, 1, 1, 0, 1]

model = RandomForestClassifier()

model.fit(X, y)

joblib.dump(model, "model.pkl")

print("Model Trained!")