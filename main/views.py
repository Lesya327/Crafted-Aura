from unicodedata import category
from django.http import HttpResponse
from django.shortcuts import render

from goods.models import Categories

def index(request):


    context = {
        'title': 'Crafted Aura - Главная',
        'content': 'Украшения ручной работы Crafted Aura',
    }

    return render(request, 'main/index.html', context)

def about(request):
    context = {
        'title': 'Crafted Aura - О нас',
        'content': "О нас",
        'text_on_page': "Текст о том какой этот магазин классный и какой хороший товар"
    }

    return render(request, 'main/about.html', context)

def contacts(request):

    context = {
        'title': 'Crafted Aura - Контактная информация',
    }
    return render(request, 'main/contacts.html', context)

def delivery(request):

    context = {
        'title': 'Crafted Aura - Доставка и оплата',
    }
    return render(request, 'main/delivery.html', context)