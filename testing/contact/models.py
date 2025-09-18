from django.db import models
from django.utils.translation import gettext as _
# Create your models here.

class Contact(models.Model):
    Name=models.CharField(_("نام"),max_length=75)
    Email=models.EmailField(_("ایمیل"))
    Subject=models.CharField(_("عنوان"),max_length=100)
    Message=models.TextField(_("متن"))
    DateTime=models.DateTimeField(auto_now=False,auto_now_add=True)