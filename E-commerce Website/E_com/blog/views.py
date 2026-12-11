from math import ceil
from django.http import HttpResponse
from django.shortcuts import render
from .models import BlogPost


# Create your views here.
def index(request):
    mypost = BlogPost.objects.all()
    print(mypost)
    return render(request, 'blog/index.html',{'mypost':mypost})

def blogPost(request, id):
    post = BlogPost.objects.filter(post_id=id)
    print(post)
    return render(request, 'blog/blogPost.html', {'post': post})