from os import access

from django.shortcuts import render
from .form import ContactUs


# Create your views here.


def contact_us(request):
    contact_form = ContactUs()
    if request.method=="POST":
        contact_form=ContactUs(request.POST)

        if contact_form.is_valid():
            contact_form.save()
    context={
        "form":contact_form
    }
    return render(request ,'contact/contact_us.html',context)