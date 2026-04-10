from django.contrib import admin
from django.urls import path, include
from .views import home

urlpatterns = [
    path('', home, name='home'),
    path('admin/', admin.site.urls),
    path('api/v1/accounts/', include('accounts.urls')),
    path('api/v1/ar/', include('ar.urls')),
    path('api/v1/dc/', include('dc.urls')),
    path('api/v1/ed/', include('ed.urls')),
    path('api/v1/co/', include('co.urls')),
    path('api/v1/bi/', include('bi.urls')),
]
