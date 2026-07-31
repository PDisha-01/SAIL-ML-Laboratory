import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Load dataset
iris = load_iris()
X = iris.data
y = iris.target

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# Feature scaling
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Add Gaussian noise to the features
np.random.seed(42)
noise_strength = 0.3  # Adjust for stronger or weaker noise
X_train_noisy = X_train_scaled + noise_strength * np.random.normal(size=X_train_scaled.shape)
X_test_noisy = X_test_scaled + noise_strength * np.random.normal(size=X_test_scaled.shape)

# Models to evaluate
models = {
    "Logistic Regression": LogisticRegression(max_iter=200, random_state=42),
    "SVC": SVC(kernel='rbf', gamma='scale', random_state=42),
    "KNN": KNeighborsClassifier(n_neighbors=5),
    "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42)
}

# Store results
results_clean = {}
results_noisy = {}

# Train and evaluate models on clean data
for name, model in models.items():
    model.fit(X_train_scaled, y_train)
    y_pred_clean = model.predict(X_test_scaled)
    acc_clean = accuracy_score(y_test, y_pred_clean)
    results_clean[name] = acc_clean

# Train and evaluate models on noisy data
for name, model in models.items():
    model.fit(X_train_noisy, y_train)
    y_pred_noisy = model.predict(X_test_noisy)
    acc_noisy = accuracy_score(y_test, y_pred_noisy)
    results_noisy[name] = acc_noisy

# Plot accuracy comparison
model_names = list(models.keys())
x = np.arange(len(model_names))
width = 0.35

plt.figure(figsize=(10, 6))
plt.bar(x - width/2, [results_clean[m] for m in model_names], width, label='Clean Data', color='skyblue')
plt.bar(x + width/2, [results_noisy[m] for m in model_names], width, label='Noisy Data', color='salmon')
plt.xticks(x, model_names)
plt.ylabel("Accuracy")
plt.title("Model Performance: Clean vs Noisy Iris Dataset")
plt.ylim(0.7, 1.01)
plt.legend()

# Add value labels
for i, model in enumerate(model_names):
    plt.text(x[i] - width/2, results_clean[model] + 0.01, f"{results_clean[model]:.2f}", ha='center')
    plt.text(x[i] + width/2, results_noisy[model] + 0.01, f"{results_noisy[model]:.2f}", ha='center')

plt.tight_layout()
plt.show()
