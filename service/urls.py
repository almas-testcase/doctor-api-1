from django.urls import path,include
from rest_framework.routers import DefaultRouter
from . import views

# Create a router 
router = DefaultRouter()
router.register('', views.ServiceView)  # create antena(for GET,PUT,POST,DELETE) for routers

urlpatterns = [
    path('', include(router.urls)),
]