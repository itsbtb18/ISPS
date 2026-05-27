from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("<path:page_name>/", views.static_page, name="static_page"),
]
