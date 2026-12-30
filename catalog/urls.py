
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('explore/', views.explore, name='explore'),
    path('tool/<slug:slug>/', views.tool_detail, name='tool_detail'),
    path('compare/', views.compare, name='compare'),
    path('compare/toggle/', views.compare_toggle, name='compare_toggle'),
]
