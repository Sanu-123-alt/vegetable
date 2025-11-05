# from django.shortcuts import render,redirect, get_object_or_404
# from.models import*
# from django.core.files.storage import FileSystemStorage
# from django.utils.datastructures import MultiValueDictKeyError
# from userapp.models import*

# # Create your views here.

# def mm(request):
#     return render(request,"index.html")

# def new(request):
#     return render(request,"dashboard.html")

# def bob(request):
#     return render(request,"vegetable.html")

# def car(request):
#     return render(request,"cardashboard.html")

# def carbook(request):
#     return render(request,"carbooking.html")

# def veg_save(request):
#     if request.method== "POST":
#         name =request.POST.get('name')
#         weight=request.POST.get('weight')
#         price=request.POST.get('price')
#         image=request.FILES.get('image')
#         data=vegetables(name=name,weight=weight,price=price,image=image)
#         data.save()
#     return redirect('bob')

# def car_save(request):
#     if request.method== "POST":
#         fullname=request.POST.get('fullname')
#         email=request.POST.get('email')
#         phone=request.POST.get('phone')
#         car=request.POST.get('car')
#         driver=request.POST.get('driver')
#         pickup=request.POST.get('pickup')
#         dropoff=request.POST.get('dropoff')
#         location=request.POST.get('location')
#         car_image=request.FILES.get('car_image')
#         cdata=carbooking(fullname=fullname,email=email,phone=phone,car=car,driver=driver,pickup=pickup,dropoff=dropoff,location=location,car_image=car_image)
#         cdata.save()
#     return render(request,'carbooking.html')


# def veg_table(request):
#      data=vegetables.objects.all()
#      return render(request,'tableform.html',{'data':data})

# def car_table(request):
#      cdata=carbooking.objects.all()
#      return render(request,'cartable.html',{'cdata':cdata})

# def edit_veg(request,id):
#     data=vegetables.objects.filter(id=id)
#     return render(request, 'veg_update.html',{'data':data})

# # def veg_update(request,id):
# #     if request.method == "POST":
# #         name=request.POST.get('name')
# #         weight=request.POST.get('weight')
# #         price=request.POST.get('price')

# def veg_update(request, id):
#     veg = get_object_or_404(vegetables, id=id)   # make sure veg exists

#     if request.method == "POST":
#         name = request.POST.get('name')
#         weight = request.POST.get('weight')
#         price = request.POST.get('price')

#         # Update normal fields
#         veg.name = name
#         veg.weight = weight
#         veg.price = price

#         # Handle image safely
#         if request.FILES.get('image'):   # only update if new image uploaded
#             img_c = request.FILES['image']
#             fs = FileSystemStorage()
#             filename = fs.save(img_c.name, img_c)
#             veg.image = filename

#         veg.save()   # save updates

#     return redirect('veg_table')
#     #     try:
#     #         img_c=request.FILES.get('image')
#     #         fs =FileSystemStorage()
#     #         up_image=fs.save(img_c.name,img_c)
#     #     except MultiValueDictKeyError:
#     #         up_image=vegetables.objects.get(id=id).image
#     #         vegetables.objects.filter(id=id).update(name=name,weight=weight,price=price,image= up_image)
#     # return redirect(veg_table)


# def delete_veg(request,id):
#     vegetables.objects.filter(id=id).delete()
#     return redirect('veg_table')

# def edit_car(request,id):
#     # dt = get_object_or_404(carbooking, id=id)
#     dt=carbooking.objects.filter(id=id)
#     return render(request, 'car_update.html',{'dt':dt})

# def car_update(request, id):
#     cars = get_object_or_404(carbooking, id=id) 

#     if request.method == "POST":
#        fullname = request.POST.get('fullname')
#        email = request.POST.get('email')
#        phone = request.POST.get('phone')
#        car = request.POST.get('car')
#        driver = request.POST.get('driver')
#        pickup = request.POST.get('pickup')
#        dropoff = request.POST.get('dropoff')
#        location = request.POST.get('location')


#         # Update normal fields
#        cars.fullname = fullname
#        cars.email = email
#        cars.phone = phone
#        cars.car = car
#        cars.driver= driver
#        cars.pickup = pickup
#        cars.dropoff = dropoff
#        cars.location = location


#     cars.save()   # save updates

#     return redirect('car_table')

# def delete_car(request,id):
#     carbooking.objects.filter(id=id).delete()
#     return redirect('car_table')

# def userdata(request):
#     udata=userregistration.objects.all()
#     return render(request,"user_table.html",{"udata":udata})

# def delete_user(request,id):
#     userregistration.objects.filter(id=id).delete()
#     return redirect('userdata')

from rest_framework.decorators import api_view,APIView
from rest_framework.response import Response
from rest_framework import status
from. models import*
from. serializers import*

@api_view(['GET', 'POST'])
def vegetable_list(request):
    if request.method=='GET':
        veggies=vegetables.objects.all()
        serializer=vegetablesModelSerilizers(veggies,many=True)
        return Response(serializer.data)
    elif request.method=='POST':
        serializer=vegetablesModelSerilizers(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    

@api_view(['GET','PUT','DELETE'])
def vegetable_details(request, pk):
    try:
        veggie=vegetables.objects.get(pk=pk)
    except vegetables.DoesNotExist:
        return Response({'error':'vegetable not found'},  status=status.HTTP_404_NOT_FOUND)
    
    if request.method=='GET':
        serializer=vegetablesModelSerilizers(veggie)
        return Response(serializer.data)
    elif request.method=='PUT':
        serializer=vegetablesModelSerilizers(veggie,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method=='DELETE':
        veggie.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


from rest_framework.decorators import APIView
from rest_framework.response import Response
from rest_framework import status
from. models import*
from. serializers import*


class VegetableList(APIView):
    def get(self, request):
        veggies=vegetables.objects.all()
        serializer=vegetablesModelSerilizers(veggies,many=True)
        return Response(serializer.data)
    
    def post(self, request):
         serializer=vegetablesModelSerilizers(data=request.data)
         if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
         return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
class VegetableDetail(APIView):
    def get_object(self,pk):
        try:
            return vegetables.objects.get(pk=pk)
        except vegetables.DoesNotExist:
            return None
    
    def get(self, request, pk):
        veggie=self.get_object(pk)
        if not veggie:
            return Response({'error': 'vegetable not found'},status=status.HTTP_404_NOT_FOUND)
        serializer=vegetablesModelSerilizers(veggie)
        return Response(serializer.data)
    
    def put(self, request, pk):
        veggie= self.get_object(pk)
        if not veggie:
            return Response({'error': 'vegetable not found'}, status=status.HTTP_404_NOT_FOUND)
        serializer=vegetablesModelSerilizers(veggie,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self, request, pk):
        veggie = self.get_object(pk) 
        if not veggie:
            return Response({'error':'Vegetables not found'},status = status.HTTP_404_NOT_FOUND)
        veggie.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)