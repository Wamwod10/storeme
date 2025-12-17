from django.contrib import admin
from django.urls import path, include, re_path

urlpatterns = [
    re_path(r'^(?P<lang>uz|ru|en|)', include('')),
    path('admin/', admin.site.urls),
    path('', include(''))
]
