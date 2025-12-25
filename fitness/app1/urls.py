from django.urls import path
from . import views
urlpatterns = [
    path('',views.index,name='index'),
    path('offer/',views.offer,name='offer'),
    path('pricelist/',views.pricelist,name='pricelist'),
    path('about/',views.about,name='about'),
    path('contact/',views.contact,name='contact'),
    path('personal-training/', views.personal_training, name='personal_training'),
    path('online-collaboration/', views.online_collaboration, name='online_collaboration'),
    path('dietary-consultation/', views.dietary_consultation, name='dietary_consultation'),
    path("signup/", views.signup_view, name="signup"),
    path('succesful/',views.succesful,name='succesful'),
    path('mycart/', views.mycart, name='mycart'),
    path('login/',views.login_view,name='login'),
    path('registaion/',views.registaion,name='registaion'),
    
   
]
