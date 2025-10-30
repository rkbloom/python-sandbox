from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views
from .api_views import ItemViewSet

router = DefaultRouter()
router.register(r'api/items', ItemViewSet, basename='api-items')

urlpatterns = [
    path('', views.ItemListView.as_view(), name='item-list'),
    path('<int:pk>/', views.ItemDetailView.as_view(), name='item-detail'),
    path('create/', views.ItemCreateView.as_view(), name='item-create'),
    path('<int:pk>/update/', views.ItemUpdateView.as_view(), name='item-update'),
    path('<int:pk>/delete/', views.ItemDeleteView.as_view(), name='item-delete'),
    path('', include(router.urls)),
]