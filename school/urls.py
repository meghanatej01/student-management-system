from django.contrib import admin
from django.urls import path,include
from . import views
from .views import mark_notification_as_read

urlpatterns = [
   path('',views.index, name="index"),
   path('dashboard/', views.dashboard, name='dashboard'), 
   path('notification/mark-as-read/', views.mark_notification_as_read, name='mark_notification_as_read' ),
   path('notification/clear-all', views.clear_all_notification, name= "clear_all_notification"),
   path('mark-read/',mark_notification_as_read,name='mark_notification_as_read')


]
