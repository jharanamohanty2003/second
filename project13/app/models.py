from django.db import models

# Create your models here.
class Topic(models.Model):
    topic_name=models.CharField(max_length=100,primary_key=True)

class Webpage(models.Model):
    topic_name=models.ForeignKey(Topic,on_delete=models.CASCADE)
    name=models.CharField()
    url=models.URLField()
    email=models.EmailField(default='mohantyjharana28@gmail.com',null=True,blank=True)
    mobile=models.CharField(default=9937355770)
class AccessRecord(models.Model):
    name=models.ForeignKey(Webpage,on_delete=models.CASCADE)
    author=models.CharField()
    date=models.DateField()
   

