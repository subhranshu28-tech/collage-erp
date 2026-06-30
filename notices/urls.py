from django.urls import path
from . import views

urlpatterns = [
    path('', views.notice_list, name='notice_list'),
    path('add/', views.notice_add, name='notice_add'),
    path('<int:pk>/', views.notice_detail, name='notice_detail'),
    path('<int:pk>/edit/', views.notice_edit, name='notice_edit'),
    path('<int:pk>/delete/', views.notice_delete, name='notice_delete'),
]
