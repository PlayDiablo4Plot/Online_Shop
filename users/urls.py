from django.urls import path, include
from .views import *

app_name = 'users'

urlpatterns = [
    path('signup/', signup, name='signup'),
    path('all_users/', get_all_user, name='get_all_user'),
    path('signin/', signin, name='signin'),
    path('signout/', signout, name='signout'),

]