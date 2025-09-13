from django.shortcuts import render, redirect
from django.contrib import messages
from .models import usersdetails, IrisPrediction
from sklearn.datasets import load_iris
import joblib, os

# Load dataset for target names
iris = load_iris()

# Load pre-trained model
MODEL_PATH = os.path.join(os.getcwd(), 'ml_model', 'iris_model.pkl')
model = joblib.load(MODEL_PATH)


def register(request):
    if request.method == "POST":
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        if usersdetails.objects.filter(username=username).exists():
            messages.error(request, "Username already taken")
        elif usersdetails.objects.filter(email=email).exists():
            messages.error(request, "Email already registered")
        else:
            usersdetails.objects.create(username=username, email=email, password=password)
            messages.success(request, "Account created! Please login.")
            return redirect('login')

    return render(request, "register.html")


def login_view(request):
    if request.method == "POST":
        email = request.POST['email']
        password = request.POST['password']

        try:
            user = usersdetails.objects.get(email=email)
            if user.password == password:
                request.session['user_id'] = user.id
                request.session['username'] = user.username
                return redirect('dashboard')
            else:
                messages.error(request, "Invalid password")
        except usersdetails.DoesNotExist:
            messages.error(request, "Email not found")

    return render(request, "login.html")


def logout_view(request):
    request.session.flush()
    return redirect('login')


def dashboard(request):
    prediction = None

    if request.method == 'POST':
        petal_length = float(request.POST.get('petal_length'))
        petal_width = float(request.POST.get('petal_width'))
        sepal_length = float(request.POST.get('sepal_length'))
        sepal_width = float(request.POST.get('sepal_width'))

        predicted_class = model.predict([[sepal_length, sepal_width, petal_length, petal_width]])[0]
        prediction = iris.target_names[predicted_class] 

    return render(request, 'dashboard.html', {'prediction': prediction})


def prediction_result(request):
    if request.method == "POST":
        sepal_length = float(request.POST['sepal_length'])
        sepal_width = float(request.POST['sepal_width'])
        petal_length = float(request.POST['petal_length'])
        petal_width = float(request.POST['petal_width'])

        prediction = model.predict([[sepal_length, sepal_width, petal_length, petal_width]])[0]
        predicted_flower = iris.target_names[prediction] 

        return render(request, "predictionresult.html", {"prediction": predicted_flower})

    return redirect('dashboard')
