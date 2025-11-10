from django.contrib import admin
from .models import Category, House, About, Q_A

admin.site.register([Category, House, About, Q_A])
