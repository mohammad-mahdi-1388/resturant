from django.urls import path
from . import views
app_name="foods"

urlpatterns=[
    path("",views.food_List,name="food_list"),
    path("<int:id>/",views.food_Ditalse,name="Ditalse")
]