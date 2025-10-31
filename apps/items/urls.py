from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views
from .api_views import ItemViewSet

# API Router
router = DefaultRouter()
router.register(r'items', ItemViewSet, basename='item')

# Web URL patterns (for Django views)
web_urlpatterns = [
    path('', views.ItemListView.as_view(), name='item-list'),
    path('<int:pk>/', views.ItemDetailView.as_view(), name='item-detail'),
    path('create/', views.ItemCreateView.as_view(), name='item-create'),
    path('<int:pk>/update/', views.ItemUpdateView.as_view(), name='item-update'),
    path('<int:pk>/delete/', views.ItemDeleteView.as_view(), name='item-delete'),
]

# API URL patterns (for REST API)
api_urlpatterns = [
    path('', include(router.urls)),
]

# Default urlpatterns for web views (backward compatibility)
urlpatterns = web_urlpatterns