
from django.shortcuts import render
import requests
import datetime
import os
from django.contrib import messages

DEFAULT_BG = "https://images.pexels.com/photos/31809293/pexels-photo-31809293/free-photo-of-dramatic-storm-clouds-over-rural-landscape.jpeg?auto=compress&w=1600&h=900&dpr=1"


def home(request):

    city = request.POST.get('city', 'kolkata').strip() or 'kolkata'

    # Get API key securely from environment variable
    api_key = os.environ.get('OPENWEATHER_API_KEY')

    day = datetime.date.today()

    if not api_key:
        messages.error(request, 'Weather API key is missing.')
        return render(request, 'index.html', {
            'description': 'Weather unavailable',
            'icon': '01d',
            'temp': '--',
            'day': day,
            'city': city,
            'image_url': DEFAULT_BG,
            'exception_occurred': True,
        })

    url = 'https://api.openweathermap.org/data/2.5/weather'

    params = {
        'q': city,
        'appid': api_key,
        'units': 'metric'
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()

        description = data['weather'][0]['description']
        icon = data['weather'][0]['icon']
        temp = data['main']['temp']

        return render(request, 'index.html', {
            'description': description,
            'icon': icon,
            'temp': temp,
            'day': day,
            'city': city,
            'image_url': DEFAULT_BG,
            'exception_occurred': False,
        })

    except requests.RequestException:
        messages.error(request, 'City information is not available.')

    except (KeyError, IndexError, TypeError, ValueError):
        messages.error(request, 'Unable to read weather information.')

    return render(request, 'index.html', {
        'description': 'Weather unavailable',
        'icon': '01d',
        'temp': '--',
        'day': day,
        'city': city,
        'image_url': DEFAULT_BG,
        'exception_occurred': True,
    })
