from django.shortcuts import render
from .models import Food
# Create your views here.


def food_List(request):
    foodList=Food.objects.all()
        
    for i in foodList:
        i.price=str(i.price).format(":,")
            
    context = {
        "food" : foodList
    }
    
    return render(request ,"foods/menu.html",context)

def food_Ditalse(request,id):
    foodDitalse=Food.objects.get(id=id)
    context={
        "ditalse": foodDitalse
    }
    return render(request,"foods/ditalse.html",context)