from .views import *
from django.urls import path, include
from rest_framework.routers import Route, DefaultRouter

router = DefaultRouter()
router.register(r'Language', LanguageView)
router.register(r'PageModels', PageModelsView)
router.register(r'Content', ContentView)
router.register(r'ContentText', ContentTextView)
router.register(r'ContentFile', ContentFileView)
router.register(r'ContentImage', ContentImageView)
router.register(r'ContentVideo', ContentVideoView)


urlpatterns = [
    path('', include(router.urls)),
]