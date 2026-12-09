from django.contrib import admin
from django.urls import path

from django_signals import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('q1/', views.question_one),
    path('q2/', views.question_two),
    path('q3/', views.question_three),
    path('rectangle/', views.rectangle_view),
]