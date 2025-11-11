from django.urls import path,include
from rest_framework.routers import DefaultRouter
from .import views

# crate  router and register with viewset 
router = DefaultRouter()
router.register('list',views.DoctorViewSet)
router.register('specialization',views.SpecializationViewSet)
router.register('designation',views.DesignationViewSet)
router.register('available_time',views.AvailableTimeViewSet)
router.register('reviews',views.ReviewViewSet)


urlpatterns = [
    path('', include(router.urls)),
]