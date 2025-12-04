from django.contrib import admin
from django.urls import path

from main.views import test_view,home_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('test/', test_view),
    path('', home_view),
]
