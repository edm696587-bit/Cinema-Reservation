from django.shortcuts import render
from django.http.response import JsonResponse
from .models import Guest , Movie , Reservation



# Create your views here.


# without REST and model function based view

def no_rest_no_model(request):
    guests = [

        {
            'id':1,
            'name':'Omer',
            'mobile': 12457854215,


        },
        {
            'id':2,
            'name':'mohamed',
            'mobile': 11231005646,


        },
    ]
    
    return JsonResponse(guests,safe= False)

# model no rest 

def no_rest_from_model(request):
    data = Guest.objects.all()
    response = {
        'guests': list(data.values('name','mobile'))

    }
    return JsonResponse(response)

# model and rest 

