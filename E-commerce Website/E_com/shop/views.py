import json
from idlelib import query
from urllib import response

from django.shortcuts import render
from django.http import HttpResponse
from .models import Product, contact as Contact , order, orderUpdate
from math import ceil
import json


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
    catprods = Product.objects.values('category','product_id')
    cats ={item['category'] for item in catprods}

    for cat in cats:
        prod = Product.objects.filter(category=cat)

        n =len(prod)
        nSlides = n // 4 + ceil((n / 4) - (n // 4))

        allprods.append([prod, range(1,nSlides), nSlides])

    params = {'allprods': allprods}
    return render(request, 'shop/index.html', params)

def serchMatch(query, item):
    return True

def search(request):
    query = request.GET.get('search')
    allprods = []
    catprods = Product.objects.values('category', 'product_id')
    cats = {item['category'] for item in catprods}

    for cat in cats:
        prodtemp = Product.objects.filter(category=cat)
        prod = [item for item in prodtemp if serchMatch(query, item)]

        n = len(prod)
        nSlides = n // 4 + ceil((n / 4) - (n // 4))

        allprods.append([prod, range(1, nSlides), nSlides])

    params = {'allprods': allprods}
    return render(request, 'shop/search.html', params)


def about(request):
    return render(request, 'shop/about.html')




def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name', '')
        email = request.POST.get('email', '')
        phone = request.POST.get('phone', '')
        desc = request.POST.get('desc', '')
        contact = Contact(name=name, email=email, phone=phone, desc=desc)
        contact.save()

        thank = True
        id = contact.msg_id
        return render(request, 'shop/contact.html', {'thank': thank, 'id': id})

    return render(request, 'shop/contact.html')



def tracker(request):
    if request.method == 'POST':
        orderId = request.POST.get('orderId', '')
        email = request.POST.get('email', '')
        try:
            orders = order.objects.filter(order_id=orderId, email=email)
            if len(orders) > 0 :
                update = orderUpdate.objects.filter(order_id=orderId)
                updates = []
                for item in update:
                    updates.append({'text': item.update_desc, 'time' : item.timestamp})
                response = json.dumps([updates, orders[0].items_json], default=str)
                return HttpResponse(response)
            else:
                return HttpResponse('{}')
        except Exception as e:
            return HttpResponse('{}')

    return render(request, 'shop/tracker.html')







def productView(request, myid):
  # frcth the product my id
    product = Product.objects.filter(product_id=myid)
    return render(request, 'shop/productView.html',{'product':product[0]})



def checkout(request):

    if request.method == 'POST':
        items_json = request.POST.get('itemsJson', '')
        name = request.POST.get('name', '')
        email = request.POST.get('email', '')
        address = request.POST.get('address', '')
        phone = request.POST.get('phone', '')

        orders = order(items_json=items_json,name=name, email=email, address= address ,phone=phone, )
        orders.save()
        update = orderUpdate(order_id=orders.order_id, update_desc="The Order Has Been Placed !")
        update.save()
        thank = True
        id = orders.order_id
        return render(request, 'shop/checkout.html', {'thank': thank, 'id': id})
    return render(request, 'shop/checkout.html')




