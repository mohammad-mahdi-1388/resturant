from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from django.utils.translation import gettext as _
from ckeditor.fields import RichTextField
# Create your models here.
class Blog(models.Model):
    choises=[
        (1,"1"),
        (2,"2"),
        (3,"3"),
        (4,"4"),
        (5,"5"),

    ]
    Title=models.CharField(_("تایتل"), max_length=50)
    Descripton=models.CharField(_("توضیحات"), max_length=250)
    Author=models.ForeignKey(User, verbose_name=_("نویسنده"), on_delete=models.CASCADE)
    DateTime=models.DateTimeField(_("زمان انتشار"), default=timezone.now)
    Image=models.ImageField(_("عکس"), upload_to="blogs/")
    Content=RichTextField(verbose_name=_('متن'))
    Category=models.ForeignKey("Category", related_name="blog" ,verbose_name=_("دسته بندی"), on_delete=models.CASCADE,blank=True,null=True)
    Tags=models.ManyToManyField("Tag", verbose_name=_("تگ ها") ,related_name="Blogs")
    Rate=models.IntegerField(_("امتیاز"), choices=choises ,default=1)
    
    def __str__(self):
        return self.Title
    
class Category(models.Model):
    Title=models.CharField(_("عنوان"), max_length=50)
    Slug=models.SlugField(_("نام لاتین"))
    DateTime=models.DateTimeField(_("زمان"), auto_now=False, auto_now_add=True)
    
    def __str__(self):
        return self.Slug

class Tag(models.Model):
    Title=models.CharField(_("عنوان"), max_length=50)
    Slug=models.SlugField(_("نام لاتین"))
    Create_at=models.DateTimeField(_("زمان انتشاز"), auto_now=False, auto_now_add=True)
    Modify_at=models.DateTimeField(_("زمان تغیرر"), auto_now=True, auto_now_add=False)
    
    def __str__(self):
        return self.Title

class Comment(models.Model):
    Name=models.CharField(_("نام "), max_length=50)
    Email=models.EmailField(_("ایمیل"), max_length=100)
    Text=models.TextField(_("متن"))
    DateTime=models.DateTimeField(_("تاریخ"), auto_now=False, auto_now_add=True)
    ReplyTo=models.ForeignKey("self" ,on_delete=models.CASCADE , related_name="Reply_id",verbose_name=_('پاسخ به'),null=True,blank=True)
    Blogs=models.ForeignKey("Blog", verbose_name=_("بلاگ"), on_delete=models.CASCADE, related_name="Comment")
    
    
    def __str__(self):
        return self.Email