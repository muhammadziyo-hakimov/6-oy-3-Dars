from django.shortcuts import render
from .models import Category, House, About, Q_A


def home(r):

    return render(r, "index.html")


def prop(r):

    return render(r, 'properties.html')


def con(r):

    return render(r, "contact.html")
