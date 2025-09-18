from django.shortcuts import render
from team.models import Team
# Create your views here.
def about(request):
    chefs=Team.objects.all()[::4]
    context={
        'chefs':chefs
    }
    return render(request,'about/about.html',context)