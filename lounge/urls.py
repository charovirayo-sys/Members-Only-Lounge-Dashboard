from django.shortcuts import redirect
from django.urls import path
from . import views

urlpatterns = [
    path("", lambda request: redirect("lounge_dashboard")),
    path("login/", views.login_view, name="login"),
    path("lounge/", views.lounge_dashboard, name="lounge_dashboard"),
    path("logout/", views.logout_view, name="logout"),
]