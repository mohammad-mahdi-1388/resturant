from django.urls import path
from .views import ourteam
app_name= "team"

urlpatterns=[
    path("",ourteam ,name="team")
]