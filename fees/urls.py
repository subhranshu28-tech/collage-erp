from django.urls import path
from . import views

urlpatterns = [
    path('', views.fee_list, name='fee_list'),
    path('add/', views.fee_add, name='fee_add'),
    path('<int:pk>/collect/', views.collect_payment, name='collect_payment'),
    path('structures/', views.fee_structure_list, name='fee_structure_list'),
    path('student/<int:student_id>/', views.student_fees, name='student_fees'),
]
