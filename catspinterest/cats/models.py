from django.db import models
from django.contrib.auth.models import User

class Board(models.Model):
    name = models.CharField(max_length=100)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="boards")

    def __str__(self):
        return self.name

class CatImage(models.Model):
    title = models.CharField(max_length=200, blank=True)
    image = models.ImageField(upload_to='cats/')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="images")
    board = models.ForeignKey(Board, on_delete=models.SET_NULL, null=True, blank=True, related_name="images")
    uploaded_at = models.DateTimeField(auto_now_add=True)
    # New field: ManyToMany for saved users
    saved_by = models.ManyToManyField(User, blank=True, related_name="saved_pins")

    def __str__(self):
        return self.title or "Cat Image"


   