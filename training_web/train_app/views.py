from django.shortcuts import render, redirect,HttpResponse
from train_app.models import test

def home(request):
    data = test.objects.all()  #getting all the data from table to django
    # dict_one = {
    #     'data': data
    # }
    
    if request.method == 'POST':
        var1 = request.POST.get('name')
        var2 = request.POST.get('number')
        
        test_instance = test (name = var1,number=var2)
        test_instance.save()
        return redirect('home')
    return render(request, 'home.html', {'data': data,})

def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')
