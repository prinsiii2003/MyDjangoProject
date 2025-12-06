from django.db import models
from django.contrib.auth.models import AbstractUser
import uuid

class CustomUser(AbstractUser):
    email_varified=models.BooleanField(default=False)

    def __str__(self):
        return self.username

class EmailVerificationToken(models.Model):
    user=models.ForeignKey(CustomUser,on_delete=models.CASCADE)
    token=models.UUIDField(default=uuid.uuid4)
    create_at=models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f'{self.user.username} - {self.token}'




    #univrsly inuq idenitfir