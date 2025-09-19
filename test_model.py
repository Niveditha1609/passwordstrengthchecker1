import joblib
import os

print(f"Current working directory: {os.getcwd()}")
model_path = os.path.join(os.getcwd(), 'phishing_model.pkl')
print(f"Resolved model path: {model_path}")
print(f"Model file exists: {os.path.exists(model_path)}")
if os.path.exists(model_path):
    model = joblib.load(model_path)
    print("Model loaded successfully")
else:
    print("Model file not found")
