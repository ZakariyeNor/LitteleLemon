from django.urls import path
from . import views
from rest_framework.authtoken.views import obtain_auth_token


urlpatterns = [
    path('categories/', views.CategoriesView.as_view()),
    path('menu-items/', views.MenuItemsView.as_view()),
    path('secret/', views.Secure, name='Secret'),
    path('manager/', views.manager_view, name='managers'),
    path('manager/', views.manager_view, name='managers'),
    path('throttle-check/', views.throttle_check, name="throttle"),
    path('throttle-check-auth/', views.throttle_check_auth, name="throttle-auth"),
    path('api-token-auth/', obtain_auth_token),
]
