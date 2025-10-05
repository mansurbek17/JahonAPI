from django.contrib import admin
from .models import *
# Register your models here.

admin.site.register([Language, PageModels, Content, ContentText, ContentFile, ContentImage, ContentVideo])