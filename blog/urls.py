from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),

    path('post/<int:id>/', views.post_detail, name='detail'),
    path('create/', views.create_post, name='create'),
    path('update/<int:id>/', views.update_post, name='update'),
    path('delete/<int:id>/', views.delete_post, name='delete'),

    path('login/', views.login_user, name='login'),
    path('signup/', views.signup, name='signup'),
    path('logout/', views.logout_user, name='logout'),
]
