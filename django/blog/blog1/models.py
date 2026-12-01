from django.db import models
from django.core.validators import FileExtensionValidator


class Post(models.Model):
	title = models.CharField(max_length=180)
	slug = models.SlugField(unique=True, max_length=200)
	excerpt = models.TextField(max_length=280)
	content = models.TextField()
	image = models.FileField(
		upload_to='posts/',
		blank=True,
		null=True,
		validators=[FileExtensionValidator(['jpg', 'jpeg', 'png', 'webp', 'gif'])],
	)
	author = models.CharField(max_length=100, default='The Editorial Desk')
	featured = models.BooleanField(default=False)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		ordering = ['-featured', '-created_at']

	def __str__(self):
		return self.title
