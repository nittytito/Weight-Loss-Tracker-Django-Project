"""
URL configuration for website project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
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

from django.urls import path
from .import views

urlpatterns = [
    path('',views.sign_up,name='signup'),
    path('login_page/',views.login_page,name='loginpage'),
    path('weight_add/',views.weight_add,name='weightadd'),
    path('weight_list/',views.weight_list,name='weightlist'),
    path('weight_edit/<int:pk>/',views.weight_edit,name='weightedit'),
    path('weight_delete/<int:pk>/',views.weight_delete,name='weightdelete'),
    path('logout_page/',views.logout_page,name='logoutpage'),
]
