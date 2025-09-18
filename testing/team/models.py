from django.db import models
from django.utils.translation import gettext as _
# Create your models here.

class Team(models.Model):
    Name=models.CharField(verbose_name=_("نام"))
    Task=models.CharField(verbose_name=_("وظیفه"),max_length=50)
    SocialInstagram=models.URLField(verbose_name=_("اینستا گرام"),blank=True,null=True)
    SocialX=models.URLField(verbose_name=_("توییتر (x)"),blank=True,null=True)
    SocialFacebook=models.URLField(verbose_name=_("فیس بوک"),blank=True,null=True)
    Photo=models.ImageField(verbose_name=_("عکس"),upload_to="team_photo/")

    def __str__(self):
        return self.Name