from itertools import count

from django.shortcuts import render ,get_object_or_404
from django.utils.functional import empty

from .models import Blog, Tag, Category, Comment
from django.db.models import Count
from .form import CommentForm
from .utilits import pageing
# Create your views here.


def blog(request):
    blog=Blog.objects.all()
    page= pageing(request,blogs=blog)
    
    context={
        "blogs":page,
        "status":""  
        }
    return render(request,"blog/blog.html",context)

def tags(request,tags):
    blogs=Blog.objects.filter(Tags__Slug=tags)
    context={
        "blogs":blogs,
        "status":"Tag"
    }
    return render(request,"blog/blog.html",context)

def categorys(request,category):
    blogs=Blog.objects.filter(Category__Slug=category)
    context={
        "blogs":blogs,
        "status":"Category"

    }
    return render(request,"blog/blog.html",context)

def blog_deatels(request,id):
    #region query
    blog=get_object_or_404(pk=id ,klass=Blog)

    tags=Tag.objects.all().filter(Blogs=blog)
    recent_add=Blog.objects.all().order_by("-DateTime")
    Featureds=Blog.objects.all().order_by("Rate")[:10]
    categorys=Category.objects.annotate(blog_count=Count('blog'))
    blogComments=Comment.objects.all().filter(Blogs=blog).filter(ReplyTo__isnull=True).annotate(comment_count=Count('Blogs'))
    #endregion
    #region form
    if request.method=="POST":
        Form=CommentForm(request.POST)
        if Form.is_valid():
            newName=Form.cleaned_data['Name']
            newEmail=Form.cleaned_data['Email']
            newText=Form.cleaned_data['Text']
            newReply=Form.cleaned_data['ReplyTo']
            comment=Comment(Name=newName,Email=newEmail,Text=newText,Blogs=blog,ReplyTo=newReply)
            comment.save()
    #endregion form

    context={
        "data":blog,
        "tag":tags,
        "recent":recent_add[:5],
        "featureds":Featureds,
        "recent_filter":recent_add[:10],
        "categorys":categorys,
        "comments": blogComments
    }
    return render(request,"blog/blog_deatel.html",context)
def search(request):
    if request.method=="GET":
        q=request.GET.get('query')
        query=Blog.objects.filter(Title__icontains=q)
        pageination=pageing(request,blogs=query)


    return render(request,template_name="blog/blog.html",
                  context={"blogs":pageination,"status":q})
