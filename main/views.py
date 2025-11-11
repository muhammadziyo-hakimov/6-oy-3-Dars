from django.shortcuts import render, get_object_or_404
from .models import Category, House, About, Q_A


def home(r):

    return render(r, "index.html")


def prop(r, pk=None):

    cats = Category.objects.filter(is_active = True)
    houses = House.objects.filter(is_active = True)
    if pk:
        houses = House.objects.filter(cat = pk, is_active = True)
    

    data = {
        'cats':cats,
        'houses':houses
    }

    return render(r, 'properties.html', context=data)


def detail(r, id):
    data = {
        'house': get_object_or_404(House, pk=id)
    }

    return render(r, 'property-details.html', context=data)


def con(r):

    return render(r, "contact.html")
