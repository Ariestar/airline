from django.urls import include, path, re_path
from django.shortcuts import redirect
from airline_app.views import *

app_name = 'airline_app'


def redirect_to(request):
    return redirect('airline_app:index')  # 重定向到名为index的路由



urlpatterns = [
    re_path(r'^about/|about.html/$', about, name='about'),
    re_path(r'^service/|service.html/$', service, name='service'),
    path('', index, name='index'),
    re_path(r'^index/|index.html/$', redirect_to),
    path('contact_form/', contact_form),
    path('service/post/', service_post),
]
