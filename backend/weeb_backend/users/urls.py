from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views
#from .views import RequestPasswordResetEmailView, PasswordResetConfirmView, UserListViewSet
#from users.views import MyTokenObtainPairView
#from rest_framework_simplejwt.views import TokenRefreshView

router = DefaultRouter()

router.register(r'', views.UserListViewSet, basename='users')

urlpatterns = [
    path('', include(router.urls)),
]