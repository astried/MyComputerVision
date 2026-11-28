from django.urls import path
from . import views

urlpatterns = [
 path('', views.home, name='home'),
 path('haar_cascades/', views.haar_cascades, name='haar_cascades'),
 path('feature_detection/', views.feature_detection, name='feature_detection')
]