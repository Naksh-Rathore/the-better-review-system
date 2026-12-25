from django.urls import path

from . import views

app_name = "companies"

urlpatterns = [
    path("view/<int:pk>/", views.view_company, name="view_company"),
    path("new/", views.create_company, name="create_company"),
]
