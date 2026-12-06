from django.shortcuts import render
from django.http import HttpResponse
from .models import Product
from math import ceil


# Create your views here.
def index(request):
    # Products = Product.objects.all()
    # print(Products)

    # n = len(Products)
    # nSlides = n//4 + ceil((n/4)-(n//4))
    # params = {'product': Products, 'range' : range(1, nSlides), 'no_of_slides': nSlides }
    # allprods = [[Products, range(1,nSlides), nSlides],
    #             [Products, range(1,nSlides), nSlides]]

    allprods = []
    catprods = Product.objects.values('category')
    cats ={item['category'] for item in catprods}

    for cat in cats:
        prod = Product.objects.filter(category=cat)

        n =len(prod)
        nSlides = n // 4 + ceil((n / 4) - (n // 4))

        allprods.append([prod, range(1,nSlides), nSlides])



    params = {'allprods': allprods}
    return render(request, 'shop/index.html', params)

def about(request):
    return render(request, 'shop/about.html')


def contact(request):
    return render(request, 'shop/contact.html')

def tracker(request):
    return HttpResponse(" This is tracker page !")

def search(request):
    return HttpResponse(" This is search page !")

# def productView(request):
#     context = { 'Product' : Product.objects.all()}
#     return render(request, 'shop/productView.html', context)


def productView(request):
    return HttpResponse(" This is productView page !")

def checkout(request):
    return HttpResponse(" This is checkout page !")


