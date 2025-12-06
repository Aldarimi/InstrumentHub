from django.shortcuts import render,redirect
from Guest.models import *
from Admin.models import *
from Distributor.models import *
from User.models import *
from django.db.models import Sum
from datetime import datetime
from django.http import JsonResponse
from django.db.models import Count
# Create your views here.

def UserHomepage(request):
    if "uid" in request.session:
        cartcount=tbl_cart.objects.filter(booking_idfk__user_idfk=request.session['uid'],cart_status=0).count()
        print(cartcount)
        return render(request,'User/Homepage.html',{'cartcount':cartcount})
    else:
        return redirect("Guest:Login")

def get_cart_count(request):
    if "uid" in request.session:
        cartcount = tbl_cart.objects.filter(
            booking_idfk__user_idfk=request.session['uid'],
            cart_status=0
        ).count()
        return JsonResponse({'cartcount': cartcount})
    return JsonResponse({'cartcount': 0})   

def Logout(request):
    del request.session["uid"]
    return redirect("Guest:Login")
       
def UserMyprofile(request):
    if "uid" in request.session:
        user=tbl_user.objects.get(id=request.session["uid"])
        return render(request,'User/UserMyprofile.html',{'user':user})
    else:
        return redirect("Guest:Login")

def Changepassword(request):
    if "uid" in request.session:
        user=tbl_user.objects.get(id=request.session["uid"])
        if request.method=="POST":
            oldpassword=request.POST.get('txtoldpassword')
            newpassword=request.POST.get('txtnewpassword')
            retypepassword=request.POST.get('txtretypepassword')
            if (user.user_password==oldpassword):
                if(newpassword==retypepassword):
                    user.user_password=newpassword
                    user.save()
                    return redirect("Guest:Login")
                else:
                    return render(request,'User/Changepassword.html',{'msg':'Password Mismatch'})
            else:
                return render(request,'User/Changepassword.html',{'msg':'Incorrect Password'})
        else:
            return render(request,'User/Changepassword.html')
    else:
        return redirect("Guest:Login")


def UserEditprofile(request):
    if "uid" in request.session:
        useredit=tbl_user.objects.get(id=request.session["uid"])
        if request.method=="POST":
            useredit.user_name=request.POST.get('txtname')
            useredit.user_email=request.POST.get('txtemail')
            useredit.user_contact=request.POST.get('txtcontact')
            useredit.user_address=request.POST.get('txtaddress')
            useredit.save()
            return redirect("User:UserMyprofile")
        else:
            return render(request,'User/UserEditprofile.html',{'usereditprofile':useredit})
    else:
        return redirect("Guest:Login")
    
def Viewproduct(request):
    if "uid" not in request.session:  # Check if user is logged in
        return redirect("Guest:Login")

    ar = [1, 2, 3, 4, 5]
    category = tbl_category.objects.all()

    if request.method == "POST":
        subcategory = tbl_subcategory.objects.get(id=request.POST.get('sel_subcategory'))
        typesize = tbl_typesize.objects.get(id=request.POST.get('sel_typesize'))
        product = tbl_product.objects.filter(subcategory_idfk=subcategory, type_idfk=typesize)
    else:
        product = tbl_product.objects.all()

    # Calculate stock and ratings for the relevant products (filtered or all)
    parry = []
    for i in product:
        total_stock = tbl_addstock.objects.filter(product_idfk=i.id).aggregate(total=Sum('stock_quantity'))['total'] or 0
        total_cart = tbl_cart.objects.filter(product_idfk=i.id, cart_status=1).aggregate(total=Sum('cart_qty'))['total'] or 0
        i.total_stock = total_stock - total_cart

        tot = 0
        ratecount = tbl_rating.objects.filter(product_idfk=i.id).count()
        if ratecount > 0:
            ratedata = tbl_rating.objects.filter(product_idfk=i.id)
            for j in ratedata:
                tot += j.rating_data
            avg = tot // ratecount
            parry.append(avg)
        else:
            parry.append(0)

    datas = zip(product, parry)
    return render(request, 'User/Viewproduct.html', {
        'datas': datas,  # Use 'datas' to match the zip object
        'ar': ar,
        'category': category,
    })
    

def AjaxSubcategory(request):
    subcat=tbl_subcategory.objects.filter(category_id=request.GET.get("did"))
    return render(request,"Distributor/AjaxSubcategory.html",{"Subcategory":subcat})
def Ajaxtypesize(request):
    cat_id=request.GET.get("tid")
    typesize=tbl_typesize.objects.filter(subcategory_idfk=cat_id)
    return render(request,"Distributor/Ajaxtypesize.html",{"typesize":typesize})

def Complaint(request,did):
    if "uid" in request.session:
        distributor_id=tbl_distributor.objects.get(id=did)
        complaint=tbl_complaint.objects.all()
        if request.method=="POST":
            title=request.POST.get("txttitle")
            content=request.POST.get("txtcontent")
            btn=request.POST.get("btnsubmit")
            user_id=tbl_user.objects.get(id=request.session['uid'])
            tbl_complaint.objects.create(complaint_title=title,complaint_content=content,user_idfk=user_id,distributor_idfk=distributor_id)
            return render(request,'User/Complaint.html',{'did':did,'complaint':complaint})
        else:
            return render(request,'User/Complaint.html',{'complaint':complaint})
    else:
        return redirect("Guest:Login")

def delcomplaint(request,cid,did):
    tbl_complaint.objects.get(id=cid).delete()
    return render(request,'User/Complaint.html',{'did':did,'msg':"Deleted"})


def Feedback(request):
    if "uid" in request.session:
        feedbackcontent=tbl_feedback.objects.all()
        if request.method=="POST":
            feedback=request.POST.get('txtcontent')
            btn=request.POST.get('btnsubmit')
            user_id=tbl_user.objects.get(id=request.session['uid'])
            tbl_feedback.objects.create(feedback_name=feedback,user_idfk=user_id)
            return redirect("User:Feedback")
        else:
            return render(request,'User/Feedback.html',{'feedbackcontent':feedbackcontent})
    else:
        return redirect("Guest:Login")

def addtocart(request,pid):
    if "uid" in request.session:
        productdata=tbl_product.objects.get(id=pid)
        userdata=tbl_user.objects.get(id=request.session["uid"])
        bookingcount=tbl_booking.objects.filter(user_idfk=userdata,booking_status=0).count()
        if bookingcount>0:
            bookingdata=tbl_booking.objects.get(user_idfk=userdata,booking_status=0)
            cartcount=tbl_cart.objects.filter(booking_idfk=bookingdata,product_idfk=productdata).count()
            if cartcount>0:
                msg="Already added"
                return render(request,"User/Viewproduct.html",{'msg':msg})
            else:
                tbl_cart.objects.create(booking_idfk=bookingdata,product_idfk=productdata)
                msg="Added To cart"
                return render(request,"User/Viewproduct.html",{'msg':msg})
        else:
            bookingdata = tbl_booking.objects.create(user_idfk=userdata)
            tbl_cart.objects.create(booking_idfk=tbl_booking.objects.get(id=bookingdata.id),product_idfk=productdata)
            msg="Added To cart"
            return render(request,"User/Viewproduct.html",{'msg':msg})
    else:
        return redirect("Guest:Login")

def Mycart(request):
    if "uid" in request.session:
        if request.method=="POST":
            bookingdata=tbl_booking.objects.get(id=request.session["bookingid"])
            bookingdata.booking_amount=request.POST.get("carttotalamt")
            bookingdata.booking_status=1
            bookingdata.save()
            cart = tbl_cart.objects.filter(booking_idfk=bookingdata)
            for i in cart:
                i.cart_status = 1
                i.save()
            return redirect("User:Productpayment")
        else:
            user=tbl_user.objects.get(id=request.session['uid'])
            
            bookcount = tbl_booking.objects.filter(user_idfk=request.session["uid"],booking_status=0).count()
            if bookcount > 0:
                book = tbl_booking.objects.get(user_idfk=request.session["uid"],booking_status=0)
                request.session["bookingid"] = book.id
                cart = tbl_cart.objects.filter(booking_idfk=book)
                for i in cart:
                    total_stock = tbl_addstock.objects.filter(product_idfk=i.product_idfk.id).aggregate(total=Sum('stock_quantity'))['total']
                    total_cart = tbl_cart.objects.filter(product_idfk=i.product_idfk.id, cart_status=1).aggregate(total=Sum('cart_qty'))['total']
                    # print(total_stock)
                    # print(total_cart)
                    if total_stock is None:
                        total_stock = 0
                    if total_cart is None:
                        total_cart = 0
                    total =  total_stock - total_cart
                    i.total_stock = total
                return render(request,"User/MyCart.html",{'cartdata':cart,'user':user})
            else:
                return render(request,"User/MyCart.html")
    else:
        return redirect("Guest:Login")
    
        

def DelCart(request,did):
   tbl_cart.objects.get(id=did).delete()
   return redirect("User:Mycart")

def CartQty(request):
   qty=request.GET.get('QTY')
   cartid=request.GET.get('ALT')
   cartdata=tbl_cart.objects.get(id=cartid)
   cartdata.cart_qty=qty
   cartdata.save()
   return redirect("User:Mycart")  

def Productpayment(request):
    if "uid" in request.session:
        bookingdata = tbl_booking.objects.get(id=request.session["bookingid"])
        amt = bookingdata.booking_amount
        if request.method == "POST":
            bookingdata.booking_status = 2
            bookingdata.save()
            cart=tbl_cart.objects.filter(booking_idfk=request.session['bookingid'])
            for c in cart:
                c.cart_status=2
                c.save()
            return redirect("User:Loader")
        else:
            return render(request,"User/Payment.html",{"total":amt})
    else:
        return redirect("Guest:Login")
    


def Loader(request):
    return render(request,"User/Loader.html")

def Paymentsuccess(request):
    return render(request,"User/Paymentsuccess.html")

def Viewbooking(request):
    if "uid" in request.session:
        booking=tbl_cart.objects.filter(booking_idfk__user_idfk=request.session['uid'])
        return render(request,'User/Viewbooking.html',{'booking':booking})
    else:
        return redirect("Guest:Login")  

def Mybooking(request,bid):
    if "uid" in request.session:
        userdata=tbl_user.objects.get(id=request.session["uid"])
        cart=tbl_cart.objects.filter(booking_idfk__user_idfk=userdata,booking_idfk__booking_status__gte=2)
        return render(request,"User/Mybooking.html",{'cart':cart}) 
    else:
        return redirect("Guest:Login")  


def Tracking(request):
    track=tbl_booking.objects.filter(user_idfk=request.session['uid'],booking_status__gte=2)
    return render(request,'User/Tracking.html',{'track':track})

def Cancel(request,cid):
    cancel=tbl_cart.objects.get(id=cid)
    cancel.cart_status=7
    cancel.save()
    return render(request,'User/Tracking.html',{'msg':'Order Cancelled'})

def Rating(request,rid):
    parray=[1,2,3,4,5]
    rid=rid
    # wdata=tbl_booking.objects.get(id=mid)
    
    counts=0
    counts=stardata=tbl_rating.objects.filter(product_idfk=rid).count()
    if counts>0:
        res=0
        stardata=tbl_rating.objects.filter(product_idfk=rid).order_by('-rating_datetime')
        for i in stardata:
            res=res+i.rating_data
        avg=res//counts
        # print(avg)
        return render(request,"User/Rating.html",{'rid':rid,'data':stardata,'ar':parray,'avg':avg,'count':counts})
    else:
         return render(request,"User/Rating.html",{'rid':rid})

def ajaxstar(request):
    parray=[1,2,3,4,5]
    rating_data=request.GET.get('rating_data')
    user=tbl_user.objects.get(id=request.session['uid'])
    rating_review=request.GET.get('rating_review')
    pid=request.GET.get('pid')
    # wdata=tbl_booking.objects.get(id=pid)
    tbl_rating.objects.create(user_idfk=user,rating_review=rating_review,rating_data=rating_data,product_idfk=tbl_product.objects.get(id=pid))
    stardata=tbl_rating.objects.filter(product_idfk=pid).order_by('-rating_datetime')
    return render(request,"User/Ajaxrating.html",{'data':stardata,'ar':parray})

def starrating(request):
    r_len = 0
    five = four = three = two = one = 0
    # cdata = tbl_booking.objects.get(id=request.GET.get("pdt"))
    rate = tbl_rating.objects.filter(product_idfk=request.GET.get("pdt"))
    ratecount = tbl_rating.objects.filter(product_idfk=request.GET.get("pdt")).count()
    for i in rate:
        if int(i.rating_data) == 5:
            five = five + 1
        elif int(i.rating_data) == 4:
            four = four + 1
        elif int(i.rating_data) == 3:
            three = three + 1
        elif int(i.rating_data) == 2:
            two = two + 1
        elif int(i.rating_data) == 1:
            one = one + 1
        else:
            five = four = three = two = one = 0
        # print(i.rating_data)
        # r_len = r_len + int(i.rating_data)
    # rlen = r_len // 5
    # print(rlen)
    result = {"five":five,"four":four,"three":three,"two":two,"one":one,"total_review":ratecount}
    return JsonResponse(result)

def UserHeader(request):
    if "uid" in request.session:
        cartcount=tbl_cart.objects.filter(booking_idfk__user_idfk=request.session['uid'],cart_status=0).count()
        print(cartcount)
        return render(request,'User/Header.html',{'cartcount':cartcount})
    else:
        return redirect("Guest:Login")

def get_product_suggestions(request):
    # Step 1: Get all bookings for the user
    user_bookings = tbl_booking.objects.filter(user_idfk=request.session['uid'])
    print(user_bookings)
    
    if not user_bookings.exists():
        return render(request, 'suggestions.html', {'suggestions': []})

    # Step 2: Get all cart items linked to these bookings
    booking_ids = user_bookings.values_list('id', flat=True)
    cart_items = tbl_cart.objects.filter(booking_idfk__in=booking_ids)
    print(booking_ids)
    print(cart_items)

    if not cart_items.exists():
        return render(request, 'suggestions.html', {'suggestions': []})

    # Step 3: Get product IDs from cart items and count occurrences
    product_ids = cart_items.values_list('product_idfk', flat=True)
    product_frequency = (
        tbl_cart.objects.filter(booking_idfk_id__in=booking_ids)
        .values('product_idfk')
        .annotate(frequency=Count('product_idfk'))
        .order_by('-frequency')
    )
    print(product_frequency)
    print(product_ids)

    # Step 4: Fetch top products (e.g., top 3 most frequent)
    top_product_ids = [item['product_idfk'] for item in product_frequency[:3]]
    suggested_products = tbl_product.objects.filter(id__in=top_product_ids)
    print(suggested_products)
    print(top_product_ids)

    # Step 5: Optionally, fetch related products (e.g., same category)
    categories = suggested_products.values_list('type_idfk', flat=True)
    related_products = tbl_product.objects.filter(type_idfk__in=categories).exclude(id__in=top_product_ids)[:5]
    print(related_products)
    print(categories)

    # Combine suggestions
    final_suggestions = list(suggested_products) + list(related_products)

    return render(request, 'User/Suggestion.html', {'suggestions': final_suggestions})
