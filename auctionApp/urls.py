from django.urls import path

from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('profile/', views.profile, name='profile'),
    path('logout/', views.logout_view, name='logout'),
    path('create/', views.create, name='create'),
    #path('view/<uuid:auctionId>/', views.view, name='view'),
    path('view/<str:auctionId>/', views.view, name='view'),
    #path('view/<uuid:auctionId>/bid/', views.bid, name='bid'),
    path('view/<str:auctionId>/bid/', views.bid, name='bid'),
    #path('view/<uuid:auctionId>/close/', views.bid, name='close'),
    path('view/<str:auctionId>/close/', views.close, name='close'),
    path('hacking/', views.hacking, name='close'),
    path('hacking/HACK_close/', views.hack_close, name='hclose'),
]