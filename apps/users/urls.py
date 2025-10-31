from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views
from .api_views import UserProfileViewSet

# API Router
router = DefaultRouter()
router.register(r'users', UserProfileViewSet, basename='user')

# Web URL patterns (for Django views)
web_urlpatterns = [
    path('', views.UserListView.as_view(), name='user-list'),
    path('<int:pk>/', views.UserDetailView.as_view(), name='user-detail'),
    path('create/', views.UserCreateView.as_view(), name='user-create'),
    path('<int:pk>/update/', views.UserUpdateView.as_view(), name='user-update'),
    path('<int:pk>/delete/', views.UserDeleteView.as_view(), name='user-delete'),
    path('register/', views.register, name='register'),
]

# API URL patterns (for REST API)
api_urlpatterns = [
    path('', include(router.urls)),
]

# Default urlpatterns for web views (backward compatibility)
urlpatterns = web_urlpatterns