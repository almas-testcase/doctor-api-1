from django.urls import path,include
from rest_framework.routers import DefaultRouter
from . import views

# create router and register viewset
router = DefaultRouter()
router.register('',views.AppointmentViewSet)


urlpatterns = [
    path('', include(router.urls)),
]