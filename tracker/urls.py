from django.urls import path
from .views import *

urlpatterns = [
    path('', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('dashboard/', dashboard, name='dashboard'),
    path('add-student/', add_student, name='add_student'),
    path('add-topic/', add_topic, name='add_topic'),
    path('add-score/', add_score, name='add_score'),
]
