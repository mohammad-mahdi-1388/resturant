from django.db import models
from django.utils.translation import gettext as _
# Create your models here.

class Contact(models.Model):
    choice=[
        (1, 1),
        (2, 2),
        (3, 3),
        (4, 4),
        (5, 5),
    ]
    Name=models.CharField(_("نام"),max_length=75)
    Email=models.EmailField(_("ایمیل"))
    Subject=models.CharField(_("عنوان"),max_length=100)
    Message=models.TextField(_("متن"))
    DateTime=models.DateTimeField(auto_now=False,auto_now_add=True)
    Rate=models.IntegerField(_("امتیاز"),choices=choice ,default=1)