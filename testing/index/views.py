from django.shortcuts import render
from foods import models
from booking.form import BookingForm
from django.http import HttpResponse
# Create your views here.


def index(request):
    food=models.Food.objects.all()
    Form = BookingForm()
    if request.method == "POST":
        Form = BookingForm(request.POST)
        if Form.is_valid():

            Form.save()


    else:
        Form = BookingForm()
    context={
        'food':food,
        'form':Form
    }
    return render(request,'index/index.html' , context)
