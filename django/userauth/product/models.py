from django.db import models

# Create your models here.


class product(models.Model):
    pid = models.AutoField(primary_key=True)
    pname = models.CharField(max_length=100)
    description = models.TextField(max_length=500)
    stock = models.IntegerField()
    pimage = models.ImageField(upload_to='images/')

    def __str__(self):
        return self.pname
    