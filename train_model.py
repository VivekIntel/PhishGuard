import pandas as pd
import pickle
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

df = pd.read_csv("phishing.csv")
X = df.drop(["Index", "class"], axis=1)
y = df["class"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

gbc = GradientBoostingClassifier(max_depth=4, learning_rate=0.7, random_state=42)
gbc.fit(X_train, y_train)

acc = accuracy_score(y_test, gbc.predict(X_test))
print(f"Model Trained! Test Accuracy: {acc*100:.2f}%")

with open("pickle/model.pkl", "wb") as f:
    pickle.dump(gbc, f)
print("Saved to pickle/model.pkl")
