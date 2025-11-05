"""
URL configuration for project1 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from .import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('veguser',views.veguser,name="veguser"),
    path('caruser',views.caruser,name="caruser"),
    path('single_veg_user/<int:id>',views.single_veg_user,name="single_veg_user"),
    path('user_auth',views.user_auth,name="user_auth"),
    path('user_save',views.user_save,name="user_save"),
    path('user_log',views.user_log,name="user_log"),
    path('checkuser',views.checkuser,name="checkuser"),
    path('userlogout',views.userlogout,name="userlogout"),
    path('userprofile',views.userprofile,name="userprofile"),
    path('user_update',views.user_update,name="user_update"),
]
