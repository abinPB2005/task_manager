from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Project(models.Model) :
    name = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.name

class Task(models.Model) :
    PRIORITY_CHOICES = [
        ('Low','Low'),
        ('Medium','Medium'),
        ('High','High'),
    ]
    user = models.ForeignKey(User,on_delete=models.CASCADE,null = True,blank=True )
    project = models.ForeignKey(Project,on_delete=models.CASCADE)
    title = models.TextField()
    priority = models.CharField(max_length=10,choices=PRIORITY_CHOICES)
    attachment = models.FileField(upload_to='attachments/',null=True,blank=True)
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
   

    def __str__(self):
        return self.title
