from django.db import models
from django.utils.translation import gettext as _

# Create your models here.
class ReservationManger(models.Manager):
    def order(self, dateTime):
        return self.order_by(dateTime)

class Reservation(models.Model):
    Choses=[
        ("1","1 People"),
        ("2","2 People"),
        ("3","3 People"),
        ("4","4 People")
    ]
    Name=models.CharField(_("نام"), max_length=50)
    Email=models.EmailField(_("ایمیل"), max_length=254)
    
    DateTime=models.DateTimeField(_("تاریخ و زمان"), auto_now=False, auto_now_add=False)
    
    Number=models.CharField(_("تعداد نفرات"), max_length=50, choices=Choses,default=1)
    
    Other=models.TextField(_("توضیحات"))

    def __str__(self):
        return self.Email