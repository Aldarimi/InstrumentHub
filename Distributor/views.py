from django.shortcuts import render,redirect
from Guest.models import *
from Admin.models import *
from Distributor.models import *
from User.models import *
from django.db.models import Sum
# Create your views here.

#Homepage
def DistributorHomepage(request):
    if "distributor_id" in request.session:
        return render(request,'Distributor/Homepage.html')
    else:
        return redirect("Guest:Login")

#Logout
def Logout(request):
    del request.session["distributor_id"]
    return redirect("Guest:Login")
        
#Profile
def DistributorMyprofile(request):
    if "distributor_id" in request.session:
        distributor=tbl_distributor.objects.get(id= request.session["distributor_id"])
        return render(request,'Distributor/DistributorMyprofile.html',{'distributor':distributor})
    else:
        return redirect("Guest:Login")

#Editprofile
def DistributorEditprofile(request):
    if "distributor_id" in request.session:
        distributoredit=tbl_distributor.objects.get(id=request.session["distributor_id"])
        if request.method=="POST":
            distributoredit.distributor_name=request.POST.get('txtname')
            distributoredit.distributor_email=request.POST.get('txtemail')
            distributoredit.save()
            return redirect("Distributor:DistributorMyprofile")
        else:
            return render(request,'Distributor/DistributorEditprofile.html',{'distributoreditprofile':distributoredit})
    else:
        return redirect("Guest:Login")


#Changepassword
def Changepassword(request):
    if "distributor_id" in request.session:
        distributor=tbl_distributor.objects.get(id=request.session["distributor_id"])
        if request.method=="POST":
            oldpassword=request.POST.get('txtoldpassword')
            newpassword=request.POST.get('txtnewpassword')
            retypepassword=request.POST.get('txtretypepassword')
            if (distributor.distributor_password==oldpassword):
                if(newpassword==retypepassword):
                    distributor.distributor_password=newpassword
                    distributor.save()
                    return redirect("Guest:Login")
                else:
                    return render(request,'Distributor/Changepassword.html',{'msg':'Password Mismatch'})
            else:
                return render(request,'Distributor/Changepassword.html',{'msg':'Incorrect Password'})
        else:
            return render(request,'Distributor/Changepassword.html')
    else:
        return redirect("Guest:Login")


#Addproduct
def Product(request):
    if "distributor_id" in request.session:
        product=tbl_product.objects.filter(distributor_idfk=request.session["distributor_id"])
        brand=tbl_brand.objects.all()
        category=tbl_category.objects.all()
        typesize=tbl_typesize.objects.all()
        if request.method=="POST":
            name=request.POST.get("txtname")
            price=request.POST.get("txtprice")
            photo=request.FILES.get("txtphoto")
            btn=request.POST.get("btnsubmit")
            brand_id=tbl_brand.objects.get(id=request.POST.get("sel_brand"))
            subcategory_id=tbl_subcategory.objects.get(id=request.POST.get("sel_subcategory"))
            typesize_id=tbl_typesize.objects.get(id=request.POST.get("sel_typesize"))
            distributor_id=tbl_distributor.objects.get(id=request.session['distributor_id'])
            tbl_product.objects.create(product_name=name,product_price=price,product_photo=photo,brand_idfk=brand_id,subcategory_idfk=subcategory_id,type_idfk=typesize_id,distributor_idfk=distributor_id)
            return redirect("Distributor:Product")
        else:
            return render(request,'Distributor/Product.html',{'product':product,'brand':brand,'typesize':typesize,'category':category})
    else:
        return redirect("Guest:Login")

def AjaxSubcategory(request):
    subcat=tbl_subcategory.objects.filter(category_id=request.GET.get("did"))
    return render(request,"Distributor/AjaxSubcategory.html",{"Subcategory":subcat})
def Ajaxtypesize(request):
    cat_id=request.GET.get("tid")
    typesize=tbl_typesize.objects.filter(subcategory_idfk=cat_id)
    return render(request,"Distributor/Ajaxtypesize.html",{"typesize":typesize})
def Ajaxbrand(request):
    type_id=request.GET.get("bid")
    brand=tbl_brand.objects.filter(type_idfk=type_id)
    return render(request,"Distributor/Ajaxbrand.html",{"brand":brand})


#Add Stock
def Addstock(request,pid):
    if "distributor_id" in request.session:
        product_id=tbl_product.objects.get(id=pid)
        stock=tbl_addstock.objects.filter(product_idfk=product_id)
        total_stock = tbl_addstock.objects.filter(product_idfk= product_id).aggregate(total=Sum('stock_quantity'))['total'] or 0
        total_cart = tbl_cart.objects.filter(product_idfk= product_id, cart_status__gt=0).aggregate(total=Sum('cart_qty'))['total'] or 0
        remaining = total_stock - total_cart

        if request.method=="POST":
            stockquantity=request.POST.get("txtstockquantity")
            tbl_addstock.objects.create(stock_quantity=stockquantity,product_idfk=product_id)
            return redirect("Distributor:Product")
        else:
            return render(request,'Distributor/Addstock.html',{'stock':stock,'remaining':remaining,'total_stock':total_stock})
    else:
        return redirect("Guest:Login")

def delproduct(request,pid):
    tbl_product.objects.get(id=pid).delete()
    return redirect("Distributor:Product")


#Feedback
def Feedback(request):
    if "distributor_id" in request.session:
        feedbackcontent=tbl_feedback.objects.all()
        if request.method=="POST":
            feedback=request.POST.get('txtcontent')
            btn=request.POST.get('btnsubmit')
            distributor_id=tbl_distributor.objects.get(id=request.session['distributor_id'])
            tbl_feedback.objects.create(feedback_name=feedback,distributor_idfk=distributor_id)
            return redirect("Distributor:Feedback") 
        else:
            return render(request,'Distributor/Feedback.html',{'feedbackcontent':feedbackcontent})
    else:
        return redirect("Guest:Login")


#Viewbooking
def Viewbooking(request):
    if "distributor_id" in request.session:
        booking=tbl_cart.objects.filter(product_idfk__distributor_idfk=request.session['distributor_id'],booking_idfk__booking_status__gte=2)
        return render(request,'Distributor/Viewbooking.html',{'booking':booking})
    else:
        return redirect("Guest:Login")

def Packed(request,pid):
    pdata=tbl_cart.objects.get(id=pid)
    pdata.cart_status=3
    pdata.save()
    return render(request,'Distributor/Viewbooking.html',{'msg':"Packed"})

def Ship(request,sid):
    ship=tbl_cart.objects.get(id=sid)
    ship.cart_status=4
    ship.save()
    return render(request,'Distributor/Viewbooking.html',{'msg':"Product ready for delivery"})

