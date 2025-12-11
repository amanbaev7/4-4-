from django.db import models

class Settings(models.Model):
    title = models.CharField(max_length=255)
    descriptions = models.TextField()
    phone = models.CharField(max_length=50)
    email = models.EmailField()
    address = models.CharField(max_length=255)
    logo = models.ImageField(upload_to='settings/logo/')

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Настройка"
        verbose_name_plural = "Настройки"

# Create your models here.
