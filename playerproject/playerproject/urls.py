"""playerproject URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from playerapp import views as pa

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',pa.home),
    path("welcome/",pa.welcome),
    path("add/",pa.add,name='add'),
    path('edit/<int:pid>/',pa.edit,name="edit"),
    path('delete/<int:pid>/',pa.delete,name='delete')
]
