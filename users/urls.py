from django.urls import path
from .views import RegisterView, LoginView,HomeView,OwnerUsersView,MemberDashboard

urlpatterns = [
    path('register/', RegisterView.as_view()),
    path('login/', LoginView.as_view()),
    path('home/', HomeView.as_view()),
    path('owner/users/', OwnerUsersView.as_view()),
    path('member/dashboard/', MemberDashboard.as_view()),
]

