from django.db import models
from django.conf import settings

# Create your models here.

def content_file_name(instance, filename):
    return '/'.join(['content', instance.user.username, filename])

class  File(models.Model):
    title = models.CharField(max_length=100)
    file = models.FileField(upload_to=content_file_name, max_length=300)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
