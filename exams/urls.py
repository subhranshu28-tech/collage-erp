from django.urls import path
from . import views

urlpatterns = [
    path('', views.exam_list, name='exam_list'),
    path('add/', views.exam_add, name='exam_add'),
    path('<int:pk>/', views.exam_detail, name='exam_detail'),
    path('<int:pk>/marks/', views.enter_marks, name='enter_marks'),
]
