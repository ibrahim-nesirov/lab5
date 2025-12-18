from .import views
from django.urls import path

app_name = 'posts'
urlpatterns = [
    path('tags/', views.tags_list, name='tags_list'),
]