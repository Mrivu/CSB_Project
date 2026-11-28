from django.urls import path

from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('profile/', views.profile, name='profile'),
    path('logout/', views.logout_view, name='logout'),
    path('create/', views.create, name='create'),
    path('view/<uuid:auctionId>/', views.view, name='view'),
    path('view/<uuid:auctionId>/bid/', views.bid, name='bid'),
    path('view/<uuid:auctionId>/close/', views.close, name='close'),
]