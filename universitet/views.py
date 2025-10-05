from django.shortcuts import render, get_object_or_404
from .serializers import *
from .models import *
from rest_framework.viewsets import ModelViewSet
from rest_framework import viewsets

class LanguageView(ModelViewSet):
    queryset = Language.objects.all()
    serializer_class = LanguageSerializer

class PageModelsView(ModelViewSet):
    queryset = PageModels.objects.all()
    serializer_class = PageModelsSerializer

class ContentView(ModelViewSet):
    queryset = Content.objects.all()
    serializer_class = ContentSerializer

class ContentTextView(ModelViewSet):
    queryset = ContentText.objects.all()
    serializer_class = ContentTextSerializer

class ContentFileView(ModelViewSet):
    queryset = ContentFile.objects.all()
    serializer_class = ContentFileSerializer

class ContentImageView(ModelViewSet):
    queryset = ContentImage.objects.all()
    serializer_class = ContentImageSerializer

class ContentVideoView(ModelViewSet):
    queryset = ContentVideo.objects.all()
    serializer_class = ContentVideoSerializer