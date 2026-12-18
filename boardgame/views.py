
import requests

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.utils import timezone

from .models import GameEvent, EventDate
from .forms import GameEventForm


def home(request):
    events = GameEvent.objects.all().order_by('-created_at')
    return render(request, 'boardgame/home.html', {'events': events})


def event_detail(request, pk):
    event = get_object_or_404(GameEvent, pk=pk)
    return render(request, 'boardgame/event_detail.html', {'event': event})


@login_required
def create_event(request):
    if request.method == 'POST':
        form = GameEventForm(request.POST)

        if form.is_valid():
            event = GameEvent.objects.create(
                title=form.cleaned_data['title'],
                game_name=form.cleaned_data['game_name'],
                description=form.cleaned_data['description'],
                location=form.cleaned_data['location'],
                postal_code=form.cleaned_data['postal_code'],
                organizer=request.user
            )

            dates = [
                form.cleaned_data['first_date'],
                form.cleaned_data['second_date'],
                form.cleaned_data['third_date'],
            ]

            for date in set(d for d in dates if d):
                EventDate.objects.create(event=event, date=date)

            return redirect('boardgame:home')
    else:
        form = GameEventForm()

    return render(request, 'boardgame/create_event.html', {'form': form})


# API 1：Open-Meteo 天气查询
def weather(request):
    locations = {
        'Kanazawa': {'name': '金沢', 'lat': 36.59, 'lon': 136.60},
        'Tokyo': {'name': '東京', 'lat': 35.68, 'lon': 139.76},
        'Osaka': {'name': '大阪', 'lat': 34.69, 'lon': 135.50},
        'Sapporo': {'name': '札幌', 'lat': 43.06, 'lon': 141.35},
        'Naha': {'name': '那覇', 'lat': 26.21, 'lon': 127.68},
    }

    city = request.GET.get('city', 'Kanazawa')
    if city not in locations:
        city = 'Kanazawa'

    selected_city = locations[city]

    context = {
        'city': selected_city['name'],
        'selected_city': city,
        'locations': locations,
        'error': None,
        'weather_data': None,
    }

    try:
        response = requests.get(
            'https://api.open-meteo.com/v1/forecast',
            params={
                'latitude': selected_city['lat'],
                'longitude': selected_city['lon'],
                'current': 'temperature_2m,wind_speed_10m,weather_code',
                'timezone': 'Asia/Tokyo'
            },
            timeout=10
        )
        response.raise_for_status()
        current = response.json()['current']

        context['weather_data'] = {
            'temperature': current['temperature_2m'],
            'windspeed': current['wind_speed_10m'],
            'weathercode': current['weather_code'],
            'time': current['time'],
        }

    except (requests.RequestException, KeyError, ValueError):
        context['error'] = '天気情報を取得できませんでした。'

    return render(request, 'boardgame/weather.html', context)


# API 2：Holidays JP 日本节假日查询
def holidays(request):
    current_year = timezone.localdate().year
    year_text = request.GET.get('year', str(current_year))

    if not year_text.isdigit():
        year = current_year
    else:
        year = int(year_text)

    if year not in [current_year - 1, current_year, current_year + 1]:
        year = current_year

    context = {
        'year': year,
        'years': [current_year - 1, current_year, current_year + 1],
        'holiday_list': [],
        'error': None,
    }

    try:
        response = requests.get(
            f'https://holidays-jp.github.io/api/v1/{year}/date.json',
            timeout=10
        )
        response.raise_for_status()

        data = response.json()
        context['holiday_list'] = [
            {'date': date, 'name': name}
            for date, name in sorted(data.items())
        ]

    except (requests.RequestException, ValueError):
        context['error'] = '祝日情報を取得できませんでした。'

    return render(request, 'boardgame/holidays.html', context)


# API 3：Zipcloud 日本邮编查询
def postal_search(request):
    zipcode = request.GET.get('zipcode', '').strip()
    results = []
    error = None

    if zipcode:
        # 去掉邮编中的连字符
        zipcode = zipcode.replace('-', '')

        if not (zipcode.isdigit() and len(zipcode) == 7):
            error = '郵便番号は7桁の数字で入力してください。'
        else:
            try:
                response = requests.get(
                    'https://zipcloud.ibsnet.co.jp/api/search',
                    params={'zipcode': zipcode},
                    timeout=10
                )
                response.raise_for_status()
                data = response.json()

                if data.get('status') == 200 and data.get('results'):
                    results = data['results']
                else:
                    error = '該当する住所が見つかりませんでした。'

            except (requests.RequestException, ValueError):
                error = '住所情報を取得できませんでした。'

    return render(
        request,
        'boardgame/postal_search.html',
        {
            'zipcode': zipcode,
            'results': results,
            'error': error,
        }
    )


