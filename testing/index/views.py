from django.shortcuts import render
from foods.models import Food
from team.models import Team
from contact.models import Contact
from booking.form import BookingForm
from django.http import HttpResponse
# Create your views here.


def index(request):
    #region query
    food=Food.objects.all()
    chefs=Team.objects.all().order_by("-DateJoin")[:4]
    opinions=Contact.objects.all().order_by("Rate").order_by("-DateTime")[:5]
    #endregion

    Form = BookingForm()
    if request.method == "POST":
        Form = BookingForm(request.POST)
        if Form.is_valid():
            Form.save()


    else:
        Form = BookingForm()
    context={
        'food':food,
        'form':Form,
        'chefs':chefs,
        'opinions':opinions
    }
    return render(request,'index/index.html' , context)
