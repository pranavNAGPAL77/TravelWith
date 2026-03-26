from django.urls import path
from . import views
urlpatterns = [
    path('index', views.index, name='index'),
    path('', views.home, name='home'),
    path('editprof', views.editprof, name='editprof'),
    path('register' , views.register, name='register'),
    path('login', views.login, name='login'),
    path('logout', views.logout, name='logout'),
    path('auto_match', views.auto_match, name='auto_match'),
    path('profile', views.profile, name='profile'),
    path("stations/", views.station_autocomplete, name="station_autocomplete"),
    # path('post/<str:pk>', views.post, name='post'),
]