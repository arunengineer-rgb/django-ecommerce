from django.urls import path
from .views import CreateAccountView,SignInView

app_name='account'
urlpatterns = [
    path('create_account',CreateAccountView.as_view(),name='create_account_link'),
    path('login',SignInView.as_view(),name='login_link')
]