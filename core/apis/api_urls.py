
from django.urls import path,include
from .api_views import *

urlpatterns = [
    path('list/<str:type>/', ListView.as_view(), name='list' ),
    
    
]