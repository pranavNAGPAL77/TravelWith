from django.contrib.auth import user_logged_in
from django.shortcuts import render,redirect
from django.http import JsonResponse
from django.views.decorators.http import require_GET
from accounts.models import Station
from django.http import HttpResponse
import templates
from .models import Userdetails
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User,auth
from django.contrib import messages
from django.db.models import Q
from datetime import timedelta,time,datetime

from django.contrib.auth.decorators import login_required


# def index(request):
#     context ={
#     'name':'patrick',
#     'age':30,
#     'nationality':'National',
#
#     }
#     return render(request,'index.html',context)

# def index(request):
#     feature1=Feature()
#     feature1.id=0
#     feature1.name='fast'
#     feature1.details='our service is very quick'
#     feature1.is_true=True
#     feature2 = Feature()
#     feature2.id = 0
#     feature2.name = 'fast'
#     feature2.details = 'our service is very quick'
#     feature2.is_true=False
#     feature3 = Feature()
#     feature3.id = 0
#     feature3.name = 'fast'
#     feature3.details = 'our service is very quick'
#     feature3.is_true=False
#     features=[feature1,feature2,feature3]
#     return render(request,'index.html',{'features':features})
# def counter(request):
#     features = Feature.objects.all()
#     return render(request,'auto_match.html',{'features':features})


    # text=request.POST['text']
    # amount=len(text.split())
    # posts=[1,2,3,4,5,'tim','tom','john',]
    # return render(request,'auto_match.html',{'amount':amount,'text':text})
def home(request):
        redirect('register')
        return render(request,'register.html')
def index(request):
    # features=Feature.objects.all()
    return render(request,'index.html')

def register(request):
 if request.method=='POST':
   username= request.POST['username']
   password= request.POST['password']
   phoneno= request.POST['phone_no']
   password2=request.POST['password2']
   if password == password2:
       # if User.objects.filter(phone_no=phone_no).exists():
       #    messages.info(request,'User with this phone_no already exists.')
       #    return redirect('register')
       if User.objects.filter(username=username).exists():
          messages.info(request,'User with this username already exists.')
          return redirect('register')
       else:
          user=User.objects.create_user(username=username,password=password)
          user.save()
          messages.info(request,'User created successfully.')
          return redirect('login')
   else :
      messages.info(request,'Password is incorrect.')
      return redirect('register')
 else:
     return render(request,'register.html')
@login_required
def auto_match(request):
    my_journey=Userdetails.objects.get(user=request.user)
    arrival_datetime=datetime.combine(
        my_journey.journeystartdate,
        my_journey.arrivaltime
    )
    matches = Userdetails.objects.filter(
        Q( train_no=my_journey.train_no,
           journeystartdate=my_journey.journeystartdate,
           )).exclude(user=request.user)
    near=Userdetails.objects.filter(
        Q( sourcestation=my_journey.sourcestation,
           journeystartdate=my_journey.journeystartdate,
           arrivaltime__range=((arrival_datetime - timedelta(minutes=50)).time(),(arrival_datetime + timedelta(minutes=50)).time()))).exclude(user=request.user)
    return render(request,'auto_match.html',{'my_journey':my_journey,'matches':matches,'near':near})


def login(request):
   if request.method=='POST':
      username= request.POST['username']
      password= request.POST['password']
      user = auth.authenticate(username=username,password=password)
      if user is not None:
              auth.login(request,user)
              messages.info(request,'User logged in successfully.')
              return redirect('index')
      else:
          messages.info(request,'Username or password is incorrect.')
          return redirect('login')
   else : return render(request,'login.html')
def logout(request):
    auth.logout(request)
    return redirect('login')
def post(request,pk):
    return render(request,'post.html',{'pk':pk})



@login_required
def editprof(request):
    userdetails,created = Userdetails.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        userdetails.sourcestation = request.POST['sourcestation']
        userdetails.destinationstation = request.POST['destinationstation']
        userdetails.train_no = request.POST['train_no']
        userdetails.journeystartdate = request.POST['journeystartdate']
        userdetails.arrivaltime = request.POST['arrivaltime']
        userdetails.destinationtime= request.POST['destinationtime']
        userdetails.journeyenddate = request.POST['journeyenddate']
        userdetails.phone_no = request.POST['phone_no']
        userdetails.save()
        return redirect('auto_match')
    return render(request, 'index.html', {'details': userdetails})
@login_required
def profile(request):
    details = Userdetails.objects.get(user=request.user)
    return render(request,'profile.html',{'details':details})

@require_GET
def station_autocomplete(request):
    query = request.GET.get("q", "").strip()
    query = query.title()
    stations = Station.objects.filter(name__icontains=query)[:10]
    data = [{"id": s.id, "name": s.name, "code": s.code} for s in stations]

    return JsonResponse(data, safe=False)

