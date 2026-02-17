from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

#  Home View
def home_view(request):
    return HttpResponse("Welcome Home!")

urlpatterns = [
    path('admin/', admin.site.urls),
    path('account/', include('account.urls')),
    path('api/account/', include('account.api_urls')),
    path('', home_view, name='home'),
    path('todo/', include('todo.urls')),
    path('api/', include('todo.api_urls')),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]
