from django.db import models
from ckeditor.fields import RichTextField
import uuid
# Create your models here.

class BannerModel(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4,editable=False)
    background_image = models.ImageField(upload_to='banner')
    title = RichTextField()
    description = RichTextField()
    tmp_btn = models.URLField(null=True, blank=True)
    tmp_text = RichTextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
class AboutModel(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4,editable=False)
    tag_line = RichTextField()
    title = RichTextField()
    description = RichTextField()
    experience = RichTextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)   

class AboutDesignModel(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4,editable=False)
    card_title = RichTextField()
    card_description = RichTextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True) 

class AboutServiceModel(models.Model):
     id = models.UUIDField(primary_key=True, default=uuid.uuid4,editable=False)
     title = RichTextField()
     description = RichTextField()
     created_at = models.DateTimeField(auto_now_add=True)
     updated_at = models.DateTimeField(auto_now=True)      
