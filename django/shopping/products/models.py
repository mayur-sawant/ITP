from django.db import models


class ProductInfo(models.Model):
	pname = models.CharField(max_length=255)
	catagory = models.CharField(max_length=255)
	price = models.DecimalField(max_digits=10, decimal_places=2)

	class Meta:
		db_table = 'productinfo'

	def __str__(self):
		return self.pname
