from django.urls import path
from .views import blog, blog_deatels, tags,categorys, search

app_name="blog"

urlpatterns = [
    path("",blog,name='blog'),
    path("<int:id>/",blog_deatels,name="blog_deatels"),
    path("tag/<slug:tags>",tags,name="tags"),
    path("category/<slug:category>",categorys,name="category"),
    path("search/", search,name="search")
]