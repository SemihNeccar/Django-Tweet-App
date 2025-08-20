from django.urls import path
from . import views
from django.contrib.auth import views as auth_views


app_name = 'tweetapp' # reverse kullanmak için

urlpatterns = [
    path('',views.listtweet,name='listtweet'), #semihneccar.com/tweetapp/
    path('addtweet/',views.addtweet,name='addtweet'),#semihneccar.com/tweetapp/addtweet
    path('addtweetbyform',views.addtweetbyform,name='addtweetbyform'),
    path('addtweetbymodelform',views.addtweetbymodelform,name='addtweetbymodelform'),
    path('logout',auth_views.LogoutView.as_view(), name="logout"),
    path('signup/',views.SignUpView.as_view(),name="signup"),
    path('deletetweet/<int:id>   ',views.deletetweet,name="deletetweet")
]
