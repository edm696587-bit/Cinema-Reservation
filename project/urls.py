
from django.contrib import admin
from django.urls import path
from tickets import views


urlpatterns = [
    path('admin/', admin.site.urls),
    # 1
    path('django/json_response_no_model/',views.no_rest_no_model),
    #2 
    path('django/json_response_from_model/',views.no_rest_from_model),
    #  
]

