from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.


def index(request):
    return HttpResponse("Hello World, You are at Blog index")


def detail(request, post_id):
    return HttpResponse(f"You are viewing post detail page. And the id is {post_id}")
