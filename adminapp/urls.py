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
from . views import *
urlpatterns = [
    # path('admin/', admin.site.urls),
    # path('mm',views.mm,name="mm"),
    # path('new',views.new,name="new"), 
    # path('bob',views.bob,name="bob"),
    # path('car',views.car,name="cardashboard.html"),
    # path('carbook',views.carbook,name="carbook"),
    # path('veg_save',views.veg_save,name="veg_save"),
    # path('veg_table',views.veg_table,name="veg_table"),
    # path('car_table',views.car_table,name="car_table"),
    # path('car_save',views.car_save,name="car_save"),
    # path('edit_veg/<int:id>/',views.edit_veg,name='edit_veg'),
    # path('veg_update/<int:id>/',views.veg_update,name="veg_update"),
    # path('delete_veg/<int:id>/',views.delete_veg,name="delete_veg"),
    # path('edit_car/<int:id>/',views.edit_car,name='edit_car'),
    # path('car_update/<int:id>/',views.car_update,name="car_update"),
    # path('delete_car/<int:id>/',views.delete_car,name="delete_car"),
    # path('userdata',views.userdata,name="userdata"),
    # path('delete_user/<int:id>/',views.delete_user,name="delete_user"),
    path('VegetableList',VegetableList.as_view(),name="VegetableList"),
    path('VegetableDetail/<int:pk>',VegetableDetail.as_view(),name="VegetableDetail"),
]

