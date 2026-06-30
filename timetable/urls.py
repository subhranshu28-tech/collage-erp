from django.urls import path
from . import views

urlpatterns = [
    path('', views.timetable_view, name='timetable_view'),
    path('add/', views.timetable_add, name='timetable_add'),
    path('<int:pk>/delete/', views.timetable_delete, name='timetable_delete'),
]
