from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from platform_API_V2.views import PostViewset

router = routers.DefaultRouter()
router.register("posts", PostViewset)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include(router.urls)), 
]