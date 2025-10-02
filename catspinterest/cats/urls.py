from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name="login"),
    path('feed/', views.feed, name="feed"),
    path('register/', views.register_view, name="register"),
    path('login/', views.login_view, name="login"),
    path('logout/', views.logout_view, name="logout"),
    path('profile/<str:username>/', views.profile_view, name="profile"),
    path('upload/', views.upload_image, name='upload_image'),
    path('create-board/', views.create_board, name='create_board'),
    path('delete/<int:image_id>/', views.delete_image, name='delete_image'),
    path('save/<int:image_id>/', views.save_pin, name='save_pin'),
    path('saved/', views.saved_pins, name='saved_pins'),

]

