from django.db import models
from django.core.exceptions import ValidationError
import os

def validate_file_extension(value):
    ext = os.path.splitext(value.name)[1]  # get file extension
    valid_extensions = [".pdf", ".doc", ".docx"]
    if not ext.lower() in valid_extensions:
        raise ValidationError("Unsupported file type. Allowed: .pdf, .doc, .docx")

class Resume(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    file = models.FileField(upload_to="resumes/", validators=[validate_file_extension])

    def __str__(self):
        return f"{self.name} - {self.email}"
