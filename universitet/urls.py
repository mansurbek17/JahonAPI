from .views import *
from django.urls import path, include
from rest_framework.routers import Route, DefaultRouter




urlpatterns = [
    # path('languages/', LanguageView.as_view(), name='languages'),
    # path('pages/', PageModelsView.as_view(), name='pages'),
    path('languages/', LanguageDetailView.as_view(), name='languages'),
    path('languages/<int:pk>/', LanguageDetailView.as_view(), name='language_detail'),

    path('pages/', PageModelsDetailView.as_view(), name='pages'),
    path('pages/<int:pk>/', PageModelsDetailView.as_view(), name='page_detail'),

    path('contents/', ContentDetailView.as_view(), name='contents'),
    path('contents/<int:pk>/', ContentDetailView.as_view(), name='content_detail'),

    path('subcontents/', ContentTextDetailView.as_view(), name='subcontents'),
    path('subcontents/<int:pk>/', ContentTextDetailView.as_view(), name='subcontent_detail'),

    path('videos/', ContentVideoDetailView.as_view(), name='videos'),
    path('videos/<int:pk>/', ContentVideoDetailView.as_view(), name='video_detail'),
]