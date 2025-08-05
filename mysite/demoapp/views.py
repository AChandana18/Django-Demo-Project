from django.shortcuts import render,HttpResponse

# Create your views here.
def homePage(request):
    context={
        'name':'Chandana',
        'stud_id':6618,
        'college': 'mrecw',
        'email': 'chandana@gmail.com',
    }
    return render(request, 'index.html',context)

def aboutus(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')

def servicepage(request):
    return render(request, 'service.html')

#Write logic for calculate simple interest
def si(request):
    if request.method == 'POST':
        principal = float(request.POST.get('principle'))
        rate = float(request.POST.get('rate'))
        time = float(request.POST.get('time'))
        si = ((principal) * (rate) * (time)) / 100
        return render(request, 'si.html', {'si': si})
    
