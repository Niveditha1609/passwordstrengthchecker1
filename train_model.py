import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import joblib
import os

# Generate synthetic phishing dataset with 29 features
# Features are categorical: -1, 0, 1
np.random.seed(42)
n_samples = 10000
n_features = 29

# Generate features: each feature is -1, 0, or 1
X = np.random.choice([-1, 0, 1], size=(n_samples, n_features))

# Generate labels: -1 for phishing, 1 for legitimate
# Assume some correlation for realism
y = np.random.choice([-1, 1], size=n_samples, p=[0.4, 0.6])  # Slightly more legitimate

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Evaluate
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"Model accuracy: {accuracy:.2f}")

# Save model
model_path = os.path.join(os.path.dirname(__file__), 'phishing_model.pkl')
joblib.dump(model, model_path)
print("Model saved as phishing_model.pkl")
