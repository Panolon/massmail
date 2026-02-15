from django.urls import path
from . import views

urlpatterns = [
    # Authentication
    path('login/', views.user_login, name='login'),
    path('register/', views.user_register, name='register'),
    path('logout/', views.user_logout, name='logout'),
    
    # Campaign management
    path('', views.home, name='home'),
    path('create/', views.create_campaign, name='create_campaign'),
    path('campaign/<uuid:pk>/', views.campaign_detail, name='campaign_detail'),
    path('campaign/<uuid:pk>/start/', views.start_campaign, name='start_campaign'),
    path('campaign/<uuid:pk>/status/', views.campaign_status, name='campaign_status'),
    path('campaign/<uuid:pk>/delete/', views.delete_campaign, name='delete_campaign'),
    path('campaign/<uuid:pk>/recipient/<int:recipient_id>/delete/', views.delete_recipient, name='delete_recipient'),
]
