from django.urls import path

from . import views

app_name = "companies"

urlpatterns = [
    path("view/<int:pk>/", views.view_company, name="view_company"),
    path("new/", views.create_company, name="create_company"),
    path("edit/<int:pk>", views.edit_company, name="edit_company"),
    path("delete/<int:pk>", views.delete_company, name="delete_company"),
]
