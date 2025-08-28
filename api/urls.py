from django.urls import path
from .views import ProtectedView, PostListCreate, index
from . import views
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [    
    path('protected/', ProtectedView.as_view(), name='protected'),
    path('posts/', PostListCreate.as_view(), name='post-list'),
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    # path('tasks/<int:pk>/', TaskDetail.as_view(), name='task-detail'),
]
