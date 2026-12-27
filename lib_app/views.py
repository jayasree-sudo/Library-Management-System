from django.shortcuts import render
from .models import Library
from django.shortcuts import render, redirect
from django.db.models import Q
# Create your views here.
def dashboard(request):
    return render(request,'dashboard.html')
def Addbook(request):
    if request.method=="POST":
        msg=''
        bid=request.POST.get('bid')
        name=request.POST.get('name')
        author=request.POST.get('author')
        genre=request.POST.get('genre')
        price=request.POST.get('price')
        copies=request.POST.get('copies')                            
        qs=Library.objects.create(bid=bid,
        name=name,author=author,genre=genre,price=price,copies=copies)
        return render(request,'addbook.html',context={'msg':'Book Added into list'})
    return render(request, 'addbook.html')
def viewbooks(request):
    qs=Library.objects.all()
    return render(request,'viewbooks.html',context={'qs':qs})
def searchbook(request):
    qs=None
    if request.method=='POST':
        search=request.POST.get('search')
        if search.isdigit():
            qs=Library.objects.filter(Q(bid=search))
        elif search.isalpha():
            qs=Library.objects.filter(Q(name=search))
        # elif not qs.exists():
        #     msg="Book Not Found"
        #     # render(request,'searchbook.html',context={'msg':'Book Not Found'})
    return render(request,'searchbook.html',context={'qs':qs})
def editbook(request,bid):
    s=Library.objects.get(bid=bid)
    return render(request, 'updatebook.html',context={'s':s})
def updatebook(request):
    if request.method=="POST":
        bid=request.POST.get('bid')
        name=request.POST.get('name')
        author=request.POST.get('author')
        genre=request.POST.get('genre')
        price=request.POST.get('price')
        copies=request.POST.get('copies')                
        Library.objects.filter(bid=bid).update(bid=bid,
                  name=name,author=author,genre=genre,price=price,copies=copies)
        return render(request,'updatebook.html',context={'msg':'Book information updated!'})
    return render(request,'updatebook.html')
def deletebook(request,bid):
    if bid!=0:
        Library.objects.get(bid=bid).delete()
        return render(request,'viewbooks.html',context={'msg':'Book Deleted!'})
    return render(request, 'viewbooks.html')


