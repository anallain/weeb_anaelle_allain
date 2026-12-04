from django.urls import path
from . import views
#from .views import RequestPasswordResetEmailView, PasswordResetConfirmView, UserListView
from .views import UserListView
#from users.views import MyTokenObtainPairView
#from rest_framework_simplejwt.views import TokenRefreshView

urlpatterns = [
    path('userslist/', UserListView.as_view(), name='users_list'),
]