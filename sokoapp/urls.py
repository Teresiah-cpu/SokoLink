
from django.contrib import admin
from django.urls import path
from sokoapp import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('error/', views.error, name='error'),
    
     #the second name is the name of the function,name=error is what is used as a link whenbrowsing
     path('blog-details/', views.blog_details, name='blog-details'),

    path('blog/', views.blog, name='blog'),

    path('index', views.index, name='index'), 

    path('portfolio/', views.portfolio, name='portfolio'), 

    path('service/', views.service, name='service'),  

    path('starter', views.starter, name='starter'), 

    path('show', views.show, name='show'), 

    path('edit/<int:id>', views.edit), 

    path('', views.register, name='register'), 

   

    path('login/', views.login_user, name='login'),




   
]
