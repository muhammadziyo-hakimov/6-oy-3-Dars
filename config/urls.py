from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path
from main.views import home, prop, con, detail

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('properties/', prop, name='prop'),
    path('properties/<int:pk>/', prop, name='prop'),
    path("contact/", con, name='contact'),
    path("details/<int:id>/", detail, name="detail")
]

urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
