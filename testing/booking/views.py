from django.shortcuts import render
from .models import Reservation
from .form import BookingForm

# Create your views here.

def booking(request):
    Form=BookingForm()
    if request.method=="POST":
        Form=BookingForm(request.POST)    
        if Form.is_valid():
            print(request.POST['Other'])
            Form.save()
            
    else:
        Form=BookingForm()
    context={
        "form":Form
    }
    # print(Form)
    return render(request,"booking/booking.html",context)
