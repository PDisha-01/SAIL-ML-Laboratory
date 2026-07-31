import pandas as pd # type: ignore
import numpy as np
from sklearn.model_selection import train_test_split, GridSearchCV, cross_val_score # type: ignore
from sklearn.pipeline import Pipeline # type: ignore
from sklearn.preprocessing import OneHotEncoder, StandardScaler, FunctionTransformer # type: ignore
from sklearn.compose import ColumnTransformer # type: ignore
from sklearn.linear_model import LogisticRegression # type: ignore
from sklearn.ensemble import RandomForestClassifier # type: ignore
from sklearn.svm import SVC # type: ignore
from xgboost import XGBClassifier # type: ignore
from sklearn.metrics import accuracy_score # type: ignore
import seaborn as sns # type: ignore
import matplotlib.pyplot as plt
import re

# Load data
df = pd.read_csv('train.csv')

# Feature engineering functions
def extract_title(df):
    # Extract title from Name column
    df = df.copy()
    df['Title'] = df['Name'].apply(lambda x: re.search(' ([A-Za-z]+)\.', x).group(1))
    # Group rare titles
    rare_titles = ['Lady', 'Countess', 'Capt', 'Col', 'Don', 'Dr', 'Major', 'Rev', 'Sir', 'Jonkheer', 'Dona']
    df['Title'] = df['Title'].replace(rare_titles, 'Rare')
    df['Title'] = df['Title'].replace({'Mlle': 'Miss', 'Ms': 'Miss', 'Mme': 'Mrs'})
    return df[['Title']]

def family_size(df):
    df = df.copy()
    df['FamilySize'] = df['SibSp'] + df['Parch'] + 1
    return df[['FamilySize']]

# Preprocessing pipelines for numeric and categorical data
numeric_features = ['Age', 'Fare', 'FamilySize']
numeric_transformer = Pipeline(steps=[
    ('imputer', FunctionTransformer(lambda x: x.fillna(x.median()))),
    ('scaler', StandardScaler())
])

categorical_features = ['Pclass', 'Sex', 'Embarked', 'Title']
categorical_transformer = Pipeline(steps=[
    ('imputer', FunctionTransformer(lambda x: x.fillna('Missing'))),
    ('onehot', OneHotEncoder(handle_unknown='ignore'))
])

# Apply feature engineering
df = pd.concat([df, extract_title(df), family_size(df)], axis=1)

# Select features and target
features = numeric_features + categorical_features
X = df[features]
y = df['Survived']

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Full preprocessing pipeline
preprocessor = ColumnTransformer(
    transformers=[
        ('num', numeric_transformer, numeric_features),
        ('cat', categorical_transformer, categorical_features)
    ])

# Define models
models = {
    'Logistic Regression': LogisticRegression(max_iter=1000, random_state=42),
    'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42),
    'SVM': SVC(probability=True, random_state=42),
    'XGBoost': XGBClassifier(use_label_encoder=False, eval_metric='logloss', random_state=42)
}

# Dictionary to store results
results = {}

for name, model in models.items():
    # Create full pipeline: preprocessing + model
    clf = Pipeline(steps=[('preprocessor', preprocessor),
                          ('classifier', model)])
    
    # Cross-validation accuracy (5 folds)
    cv_scores = cross_val_score(clf, X_train, y_train, cv=5, scoring='accuracy')
    
    print(f"{name} CV Accuracy: {cv_scores.mean():.4f} ± {cv_scores.std():.4f}")
    
    # Fit on full training data
    clf.fit(X_train, y_train)
    
    # Predict and evaluate on test set
    preds = clf.predict(X_test)
    test_acc = accuracy_score(y_test, preds)
    print(f"{name} Test Accuracy: {test_acc:.4f}\n")
    
    results[name] = test_acc

# Plot model comparison
sns.barplot(x=list(results.keys()), y=list(results.values()))
plt.title('Model Accuracy Comparison on Titanic Dataset')
plt.ylabel('Accuracy')
plt.ylim(0.7, 1)
plt.show()


# Hyperparameter tuning example: Random Forest
param_grid = {
    'classifier__n_estimators': [50, 100, 200],
    'classifier__max_depth': [None, 5, 10],
    'classifier__min_samples_split': [2, 5]
}

rf_pipeline = Pipeline(steps=[('preprocessor', preprocessor),
                              ('classifier', RandomForestClassifier(random_state=42))])

grid_search = GridSearchCV(rf_pipeline, param_grid, cv=5, scoring='accuracy')
grid_search.fit(X_train, y_train)

print("Best RF params:", grid_search.best_params_)
print(f"Best RF CV score: {grid_search.best_score_:.4f}")

# Evaluate tuned RF on test set
best_rf = grid_search.best_estimator_
rf_test_preds = best_rf.predict(X_test)
print(f"Tuned RF Test Accuracy: {accuracy_score(y_test, rf_test_preds):.4f}")
