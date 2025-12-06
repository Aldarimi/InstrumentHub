from django.shortcuts import render,redirect
from Guest.models import *
from Admin.models import *
from User.models import *
from Distributor.models import *

# Create your views here.
def DeliveryboyHomepage(request):
    if "deliveryboy_id" in request.session:
        return render(request,'Deliveryboy/Homepage.html')
    else:
        return redirect("Guest:Login")

def Logout(request):
    del request.session["deliveryboy_id"]
    return redirect("Guest:Login")
        
def DeliveryboyMyprofile(request):
    if "deliveryboy_id" in request.session:
        deliveryboy=tbl_deliveryboy.objects.get(id= request.session["deliveryboy_id"])
        return render(request,'Deliveryboy/DeliveryboyMyprofile.html',{'deliveryboy':deliveryboy})
    else:
        return redirect("Guest:Login")

def DeliveryboyEditprofile(request):
    if "deliveryboy_id" in request.session:
        deliveryboyedit=tbl_deliveryboy.objects.get(id=request.session["deliveryboy_id"])
        if request.method=="POST":
            deliveryboyedit.deliveryboy_name=request.POST.get('txtname')
            deliveryboyedit.deliveryboy_email=request.POST.get('txtemail')
            deliveryboyedit.save()
            return redirect("Deliveryboy:DeliveryboyMyprofile")
        else:
            return render(request,'Deliveryboy/DeliveryboyEditprofile.html',{'deliveryboyeditprofile':deliveryboyedit})
    else:
        return redirect("Guest:Login")

def DeliveryboyChangepassword(request):
    if "deliveryboy_id" in request.session:
        deliveryboy=tbl_deliveryboy.objects.get(id=request.session["deliveryboy_id"])
        if request.method=="POST":
            oldpassword=request.POST.get('txtoldpassword')
            newpassword=request.POST.get('txtnewpassword')
            retypepassword=request.POST.get('txtretypepassword')
            if (deliveryboy.deliveryboy_password==oldpassword):
                if(newpassword==retypepassword):
                    deliveryboy.deliveryboy_password=newpassword
                    deliveryboy.save()
                    return redirect("Guest:Login")
                else:
                    return render(request,'Deliveryboy/Changepassword.html',{'msg':'Password Mismatch'})
            else:
                return render(request,'Deliveryboy/Changepassword.html',{'msg':'Incorrect Password'})
        else:
            return render(request,'Deliveryboy/Changepassword.html')
    else:
        return redirect("Guest:Login")

def Vieworders(request):
    if "deliveryboy_id" in request.session:
        orders=tbl_cart.objects.filter(product_idfk__distributor_idfk__place_idfk__city_id=request.session['city_id'],cart_status=4)
        return render(request,'Deliveryboy/Vieworders.html',{'orders':orders})
    else:
        return redirect("Guest:Login")

def Collectorders(request,cid):
    collect=tbl_cart.objects.get(id=cid)
    collect.cart_status=5
    collect.save()
    return render(request,'Deliveryboy/Vieworders.html',{'msg':"Order Collected"})

def Myorder(request):
    if "deliveryboy_id" in request.session:
        myorder=tbl_cart.objects.filter(product_idfk__distributor_idfk__place_idfk__city_id=request.session['city_id'],cart_status__gte=5)
        return render(request,'Deliveryboy/Myorder.html',{'myorder':myorder})
    else:
        return redirect("Guest:Login")

def Deliveryorder(request,did):
    delivery=tbl_cart.objects.get(id=did)
    delivery.cart_status=6
    delivery.save()
    return render(request,'Deliveryboy/Myorder.html',{'msg':"Order delivered"})

def Delivery(request):
     if "deliveryboy_id" in request.session:
        delivery=tbl_cart.objects.filter(product_idfk__distributor_idfk__place_idfk__city_id=request.session['city_id'],cart_status__gte=6)
        return render(request,'Deliveryboy/Deliveredorder.html',{'delivery':delivery})
     else:
        return redirect("Guest:Login")





