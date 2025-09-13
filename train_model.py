from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import joblib
import os

# Load dataset
iris = load_iris()
X, y = iris.data, iris.target

# Split dataset (optional, but good practice)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

accuracy = model.score(X_test, y_test)
print(f"✅ Model trained with accuracy: {accuracy:.2f}")


MODEL_DIR = os.path.join(os.getcwd(), 'ml_model')
os.makedirs(MODEL_DIR, exist_ok=True)
MODEL_PATH = os.path.join(MODEL_DIR, 'iris_model.pkl')

joblib.dump(model, MODEL_PATH)
print(f"📂 Model saved at: {MODEL_PATH}")
