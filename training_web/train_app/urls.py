from django.urls import path
from .views import home, about, contact  # ✅ Make sure views are imported

urlpatterns = [
    path('', home, name='home'),           # ✅ Commas after each path
    path('about/', about, name='about'),
    path('contact/', contact, name='contact'),
]
