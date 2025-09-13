from django.db import models



class usersdetails(models.Model):
    username = models.CharField(max_length=100, unique=True)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=255)  

    def __str__(self):
        return self.username


class IrisPrediction(models.Model):
    user = models.ForeignKey(usersdetails, on_delete=models.CASCADE)
    petal_length = models.FloatField()
    petal_width = models.FloatField()
    sepal_length = models.FloatField()
    sepal_width = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Iris Prediction by {self.user.username} at {self.created_at.strftime('%Y-%m-%d %H:%M:%S')}"