from django.db import models

# Create your models here.
class book(models.Model):
   bid = models.AutoField(primary_key=True)
   book_name = models.CharField(max_length=200)
   available = models.BooleanField(default=True)
   price = models.DecimalField(max_digits=10, decimal_places=2)
   pdate = models.DateField(auto_now_add=True)
   author = models.CharField(max_length=100) 

   
   def __str__(self):
       return self.book_name