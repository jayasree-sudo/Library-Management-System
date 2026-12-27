from django.db import models
# Create your models here.
class Library(models.Model):
    bid=models.IntegerField(primary_key=True) 
    name=models.CharField(max_length=50)
    author=models.CharField(max_length=30)
    genre=models.CharField(max_length=20)
    price=models.FloatField()
    copies = models.IntegerField()
    def __str__(self):
        return self.name
    class Meta:
        db_table="library"
