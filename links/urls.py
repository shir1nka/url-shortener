from django.urls import path
from . import views

urlpatterns = [
    path('create/', views.create_short_link, name='create_short_link'),
    path('<str:short_code>/', views.redirect_short_link, name='redirect_short_link'),
    path('qr/<str:short_code>/', views.get_qr_code, name='get_qr_code'),
]
