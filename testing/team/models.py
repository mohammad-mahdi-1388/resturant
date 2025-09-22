from django.db import models
from django.utils.translation import gettext as _
from django.utils import timezone
# Create your models here.

class Team(models.Model):
    Name=models.CharField(verbose_name=_("نام"))
    Task=models.CharField(verbose_name=_("وظیفه"),max_length=50)
    SocialInstagram=models.URLField(verbose_name=_("اینستا گرام"),blank=True,null=True)
    SocialX=models.URLField(verbose_name=_("توییتر (x)"),blank=True,null=True)
    SocialFacebook=models.URLField(verbose_name=_("فیس بوک"),blank=True,null=True)
    Photo=models.ImageField(verbose_name=_("عکس"),upload_to="team_photo/")
    DateJoin=models.DateField(auto_now=False,auto_now_add=True,)
    def __str__(self):
        return self.Name