from django.db import models
from django.utils.translation import gettext as _
from foods.RateChose import Chose as chose
# Create your models here.
class Food(models.Model):

    CHOSES=[
        ("launch","نهار"),
        ("breakfast","صبحانه"),
        ("dinner","شام"),

    ]
        
    name=models.CharField(_('نام'),max_length=100)
    description=models.CharField(_('توضیحات'),max_length=50)
    
    rate=models.IntegerField(_('امتیاز'),choices=chose ,default=chose.ONE)
    
    price=models.IntegerField(_('قیمت'),default=0 )
    
    foodType=models.CharField(_('نوع غذا'), choices=CHOSES,default="breakfast")
    
    time=models.TimeField(_('زمان لازم برای آماده شدن'))
    pub_date=models.DateField(_('زمان انتشار'))
    
    photo=models.ImageField(_('تصویر'),upload_to="foods/")
    
    def __str__(self):
        return self.name