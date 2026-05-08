from django.db import models

# Create your models here.

from django.db import models
from django.contrib.auth.models import User

# Create your models here.

# class Subject(models.Model):
    
#     SUBJECT_CHOICES = [
#         ("Python","Python"),
#         ("Django","Django"),
#         ("SQL","SQL"),
#         ("HTML","HTML"),
#         ("API","API"),
#         ("GenAI","GenAI"),
#     ]
        

    
#     subject_name = models.CharField(choices=SUBJECT_CHOICES)
    


class Note(models.Model):
    
    SUBJECT_CHOICES = [
        ("PYTHON","PYTHON"),
        ("DJANGO","DJANGO"),
        ("SQL","SQL"),
        ("HTML","HTML"),
        ("CSS","CSS"),
        ("JAVASCRIPTS","JAVASCRIPTS"),
        ("JAVA","JAVA"),
        ("API","API"),
        ("GENAI","GENAI"),
    ]
        

    
    # user = models.ForeignKey(User, on_delete=models.CASCADE)
    
    title = models.CharField(max_length=200)
    # subject = models.ForeignKey(Subject,on_delete=models.CASCADE) # Subject Name
    subject = models.CharField(choices=SUBJECT_CHOICES) # Subject Name
    content = models.TextField() # Normal Study Notes
    code_content = models.TextField(blank=True, null=True) # Code snippet ke liye
    pdf_file = models.FileField(upload_to='notes_pdfs/', blank=True, null=True) # PDF upload
    created_at = models.DateTimeField(auto_now_add=True)
