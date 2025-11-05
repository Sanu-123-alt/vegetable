from django.shortcuts import render,redirect
from.models import*
from adminapp.models import*
# Create your views here.

def veguser(request):
 data= vegetables.objects.all()
 return render(request,"user_vegetable.html",{'data':data})

def caruser(request):
 cdata= carbooking.objects.all()
 return render(request,"car_user.html",{'cdata':cdata})

def single_veg_user(request,id):
  data= vegetables.objects.filter(id=id)
  return render(request,"singledetails.html",{'data':data})

def user_auth(request):
    return render(request,"userregistration.html")

def user_save(request):
    if request.method== "POST":
        name =request.POST.get('name')
        email=request.POST.get('email')
        phone=request.POST.get('phone')
        password=request.POST.get('password')
        data=userregistration(name=name,email=email,phone=phone,password=password)
        data.save()
    return redirect('user_auth')

def user_log(request):
   return render(request,"user_login.html")

def checkuser(request):
   if request.method == "POST":
      email=request.POST.get('email')
      password=request.POST.get('password')
      if userregistration.objects.filter(email=email,password=password).exists():
         data=userregistration.objects.filter(email=email,password=password).values('name','phone','id').first()
         request.session['u_id'] = data['id']
         request.session['u_name'] = data['name']
         request.session['u_email'] = email
         request.session['u_password'] = password
         request.session['u_phone'] = data['phone']
         return redirect('veguser')
      elif "admin@gmail.com"==email and "admin"==password:
         return redirect('new')
      else:
         return render(request,"user_login.html",{'msg':"invalid user credentials"})
   else:
        return redirect('user_log')
   
def userlogout(request):
    del request.session['u_id']
    del request.session['u_phone']
    del request.session['u_email']
    del request.session['u_name']
    del request.session['u_password']
    return redirect('user_log')

def userprofile(request):
   name = request.session.get('u_name')
   email = request.session.get('u_email')
   phone = request.session.get('u_phone')
   password = request.session.get('u_password')

   usr_data ={
      'usr_name' : name,
      'usr_email' : email,
      'usr_phone' : phone,
      'usr_password' : password,
       }
   return render(request,"profile.html", usr_data)


def user_update(request):
    if request.method == "POST":
        try:
            
            user = userregistration.objects.get(id=request.session['u_id'])

            
            user.name = request.POST.get('name')
            user.email = request.POST.get('email')
            user.phone = request.POST.get('phone')

            password = request.POST.get('password')
            if password:   
                user.password = password

            user.save()

         
            request.session['u_name'] = user.name
            request.session['u_email'] = user.email
            request.session['u_phone'] = user.phone
            request.session['u_password'] = user.password

            return redirect('userprofile')

        except userregistration.DoesNotExist:
            return redirect('userprofile')
    else:
        return redirect('userprofile')

