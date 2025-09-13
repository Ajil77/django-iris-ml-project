🌸 Iris Flower Classification – Django + Machine Learning

This is a Django-based web application that integrates a Machine Learning model to classify Iris flower species (Setosa, Versicolor, Virginica) from user-provided input (sepal length/width and petal length/width).

The ML model is trained using Random Forest Classifier on the classic Iris dataset.
The web app provides:

User registration and login

Dashboard with prediction form

Real-time classification results

Clean UI with Bootstrap styling


⚙️ Tech Stack

Backend: Django 5.x (Python 3.11)

Frontend: HTML, CSS, Bootstrap 5

Database: SQLite3 (default Django DB)

Machine Learning: Scikit-learn (RandomForestClassifier)

Model Persistence: Joblib (iris_model.pkl)
Machine Learning

Dataset: Iris dataset from sklearn.datasets

Algorithm: Random Forest Classifier

Accuracy: ~96–98% on test data

Persistence: Model saved as iris_model.pkl using joblib

 Features

✅ User registration & login
✅ Predict flower species from input values
✅ Dashboard & result display
✅ Pre-trained ML model included
✅ Admin management via Django Admin


requirements.txt
# Core framework
Django>=5.0,<6.0

# Machine Learning
scikit-learn>=1.4
joblib>=1.3
numpy>=1.26
scipy>=1.13
