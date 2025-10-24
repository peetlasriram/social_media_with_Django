from django.urls import path
from django.contrib.auth import views 
from.views import  dashboard

urlpatterns = [
    path("", views.LoginView.as_view(),name="login"),
    path("logout/", views.LogoutView.as_view(),name="logout"),
    path("dashboard/",dashboard,name="dashboard")
]
