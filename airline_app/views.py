from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from django.http import HttpResponse
from django.shortcuts import render
from .form import *


@csrf_exempt
def index(request, *args, **kwargs):
    with open('airline_app/static/index.html', 'r', encoding='utf-8') as file:
        html_content = file.read()

    # 返回 HTML 内容
    return HttpResponse(html_content, content_type='text/html')


@csrf_exempt
def about(request, *args, **kwargs):
    with open('airline_app/static/about.html', 'r', encoding='utf-8') as file:
        html_content = file.read()

    # 返回 HTML 内容
    return HttpResponse(html_content, content_type='text/html')


@csrf_exempt
def service(request, *args, **kwargs):
    with open('airline_app/static/service.html', 'r', encoding='utf-8') as file:
        html_content = file.read()

    # 返回 HTML 内容
    return HttpResponse(html_content, content_type='text/html')

# services


@csrf_exempt
def contact_form(request, *args, **kwargs):
    if request.method == 'POST':
        form = Contact_Form(request.POST)
        if form.is_valid():
            form.save()
            return JsonResponse({'success': True})


@csrf_exempt
def service_post(request, *args, **kwargs):
    if request.method == 'POST':
        form = Service_Post_Form(request.POST)
        if form.is_valid():
            form.save()
            return JsonResponse({'success': True})
