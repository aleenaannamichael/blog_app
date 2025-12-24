from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('add/', views.add_post, name='add'),
    path('view/<int:id>/', views.view_post, name='view'),
    path('edit/<int:id>/', views.edit_post, name='edit'),
    path('delete/<int:id>/', views.delete_post, name='delete'),
]
