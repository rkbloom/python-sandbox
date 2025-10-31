from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from apps.users.urls import api_urlpatterns as users_api_urls
from apps.items.urls import api_urlpatterns as items_api_urls

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('apps.core.urls')),

    # Web views
    path('users/', include('apps.users.urls')),
    path('items/', include('apps.items.urls')),

    # API endpoints
    path('api/', include(users_api_urls)),
    path('api/', include(items_api_urls)),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)