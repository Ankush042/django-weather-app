from django.shortcuts import render
import requests
import datetime
from django.contrib import messages
DEFAULT_BG = "https://images.pexels.com/photos/31809293/pexels-photo-31809293/free-photo-of-dramatic-storm-clouds-over-rural-landscape.jpeg?auto=compress&w=1600&h=900&dpr=1"




# Create your views here.
def home(request):

    if 'city' in request.POST:
        city=request.POST['city']
    else:
        city='kolkata'
    url=f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid=a2ec1211e2e33802e4af575c62d86e7d'
    PARAMS={'units':'metric'}

    try:
        data =requests.get(url,PARAMS).json()
        
           
        description =data['weather'][0]['description']
        icon=data['weather'][0]['icon']
        temp=data['main']['temp']
            
        day=datetime.date.today()
            
        return render(request,'index.html',{'description':description,'icon':icon,'temp':temp,'day':day ,'city':city,'image_url': DEFAULT_BG,'exception_ocured':False, })
    except:
        exception_occured=True
        messages.error(request,'enter data is not available')
        day=datetime.date.today()

        return render(request,'index.html',{'description':'clear sky','icon':'01d','temp':'25','day':day ,'image_url': DEFAULT_BG,'city':'kolkata','exception_ocured':False })
            