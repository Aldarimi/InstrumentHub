from django.shortcuts import render,redirect
from Admin.models import *
from Guest.models import *
from Distributor.models import *
from User.models import *
from django.db.models import Sum

# Create your views here.


#Logout
def Logout(request):
    del request.session["aid"]
    return redirect("Guest:Login")

#District
def District(request):
        dis=tbl_district.objects.all()
        if request.method=="POST":
            a=request.POST.get('txtno1')
            btn=request.POST.get('btnadd')
            districtcount=tbl_district.objects.filter(district_name=a).count()
            if districtcount>0:
                return render(request,'Admin/District.html',{'msg':'Already Entered'})
            else:
                tbl_district.objects.create(district_name=a)
                return redirect("Admin:District")
        else:
            return render(request,'Admin/District.html',{'district':dis})
def deldistrict(request,did):
    tbl_district.objects.get(id=did).delete()
    return redirect("Admin:District")
def editdistrict(request,did):
    dis=tbl_district.objects.all()
    dist=tbl_district.objects.get(id=did)
    if request.method=="POST":
        dist.district_name=request.POST.get("txtno1")
        dist.save()
        return redirect("Admin:District")
    else:
        return render(request,'Admin/District.html',{'district':dis,'dist':dist})

#Category
def Category(request):
    cat=tbl_category.objects.all()
    if request.method=="POST":
        a=request.POST.get('txtno1')
        btn=request.POST.get('btnadd')
        tbl_category.objects.create(category_name=a)
        return redirect("Admin:Category")
    else:
        return render(request,'Admin/Category.html',{'category':cat})
def delcategory(request,cid):
    tbl_category.objects.get(id=cid).delete()
    return redirect("Admin:Category")
def editcategory(request,cid):
    cat=tbl_category.objects.all()
    cate=tbl_category.objects.get(id=cid)
    if request.method=="POST":
        cate.category_name=request.POST.get("txtno1")
        cate.save()
        return redirect("Admin:Category")
    else:
        return render(request,'Admin/Category.html',{'c':cate,'category':cat})


#Sub-Category
def Subcategory(request):
    category=tbl_category.objects.all()
    subcategory=tbl_subcategory.objects.all()
    if request.method=="POST":
        name=request.POST.get("txtsubcategory")
        btn=request.POST.get("btnsubmit")
        cat=tbl_category.objects.get(id=request.POST.get("sel_category"))
        tbl_subcategory.objects.create(category_id=cat,subcategory_name=name)
        return redirect("Admin:Subcategory")
    else:
        return render(request,'Admin/Subcategory.html',{'category':category,'subcategory':subcategory})
def delsubcategory(request,sid):
    tbl_subcategory.objects.get(id=sid).delete()
    return redirect("Admin:Subcategory")
def editsubcategory(request,sid):
    category=tbl_category.objects.all()
    subcat=tbl_subcategory.objects.get(id=sid)
    if request.method=="POST":
        subcat.subcategory_name=request.POST.get("txtsubcategory")
        subcat.save()
        return redirect("Admin:Subcategory")
    else:
        return render(request,'Admin/Subcategory.html',{'subcat':subcat,'category':category})


#Brand
def Brand(request):
    category=tbl_category.objects.all()
    brand=tbl_brand.objects.all()
    if request.method=="POST":
        a=request.POST.get('txtbrand')
        c=tbl_category.objects.get(id=request.POST.get('sel_category'))
        sub=tbl_subcategory.objects.get(id=request.POST.get('sel_subcategory'))
        typesize=tbl_typesize.objects.get(id=request.POST.get('sel_typesize'))
        btn=request.POST.get('btnadd')
        tbl_brand.objects.create(brand_name=a,type_idfk=typesize)
        return redirect("Admin:Brand")
    else:
        return render(request,'Admin/Brand.html',{'brand':brand,'category':category})
def delbrand(request,bid):
    tbl_brand.objects.get(id=bid).delete()
    return redirect("Admin:Brand")
def editbrand(request,bid):
    editbrand=tbl_brand.objects.get(id=bid)
    if request.method=="POST":
        editbrand.brand_name=request.POST.get('txtbrand')
        editbrand.save()
        return redirect("Admin:Brand")
    else:
        return render(request,'Admin/Brand.html',{'editbrand':editbrand})
def Ajaxtypesize(request):
    subcategory_id=request.GET.get("did")
    typesize_id=tbl_typesize.objects.filter(subcategory_idfk=subcategory_id)
    return render(request,"Admin/Ajaxtypesize.html",{"typesize_id":typesize_id})


#Type
def Typesize(request):
    category=tbl_category.objects.all()
    subcategory=tbl_subcategory.objects.all()
    typesize=tbl_typesize.objects.all()
    if request.method=="POST":
        typesizename=request.POST.get('txttype')
        subcategory_id=tbl_subcategory.objects.get(id=request.POST.get("sel_subcategory"))
        btn=request.POST.get('btnsubmit')
        tbl_typesize.objects.create(typesize_name=typesizename,subcategory_idfk=subcategory_id)
        return redirect("Admin:Typesize")
    else:
        return render(request,'Admin/Typesize.html',{'typesize':typesize,'category':category,'subcategory':subcategory})
def deltypesize(request,tid):
    tbl_typesize.objects.get(id=tid).delete()
    return redirect("Admin:Typesize")
def edittypesize(request,tid):
    category=tbl_category.objects.all()
    subcategory=tbl_subcategory.objects.all()
    edittypesize=tbl_typesize.objects.get(id=tid)
    if request.method=="POST":
        edittypesize.typesize_name=request.POST.get('txttype')
        edittypesize.save()
        return redirect("Admin:Typesize")
    else:
        return render(request,'Admin/Typesize.html',{'edittypesize':edittypesize,'category':category,'subcategory':subcategory})
def Ajaxsubcategory(request):
    cat_id=request.GET.get("did")
    subcategory_id=tbl_subcategory.objects.filter(category_id=cat_id)
    return render(request,"Admin/Ajaxsubcategory.html",{"subcategory_id":subcategory_id})

# def Department(request):
#     if request.method=="POST":
#         a=request.POST.get('txtdept')
#         btn=request.POST.get('btnadd')
#         tbl_department.objects.create(dept_name=a)
#         return redirect("Admin:Department")
#     else:
#         return render(request,'Admin/Department.html')


#Admin Registration
def Registration(request):
    r=tbl_admin.objects.all()
    if request.method=="POST":
        a=request.POST.get('txtno1')
        b=request.POST.get('txtno2')
        c=request.POST.get('txtno3')
        btn=request.POST.get("bthadd")
        tbl_admin.objects.create(admin_name=a,admin_email=b,admin_password=c)
        return redirect("Admin:Registration")
    else:
        return render(request,'Admin/Registration.html',{'reg':r})
def delregistration(request,rid):
    tbl_admin.objects.get(id=rid).delete()
    return redirect("Admin:Registration")
def editregistration(request,rid):
    #r=tbl_registration.objects.all()
    e=tbl_admin.objects.get(id=rid)
    if request.method=="POST":
        e.admin_name=request.POST.get("txtno1")
        e.admin_email=request.POST.get("txtno2")
        e.admin_password=request.POST.get("txtno3")
        e.save()
        return redirect("Admin:Registration")
    else:
        return render(request,'Admin/Registration.html',{'regedit':e})
def Ajaxcity(request):
    dist_id=request.GET.get("did")
    city_id=tbl_city.objects.filter(district_id=dist_id)
    return render(request,"Admin/Ajaxcity.html",{"city_id":city_id})


#Homepage
def AdminHomepage(request):
    distributors=tbl_distributor.objects.all().count()
    users=tbl_user.objects.all().count()
    deliverypartner=tbl_deliveryboy.objects.all().count()
    cart=tbl_cart.objects.all()
    total_amount = tbl_booking.objects.aggregate(Sum('booking_amount')).get('booking_amount__sum') or 0
    return render(request,'Admin/Homepage.html',{'discount':distributors,'user':users,'delivery':deliverypartner,'product':cart,'amount':total_amount})

#City
def City(request):
    dis=tbl_district.objects.all()
    city=tbl_city.objects.all()
    if request.method=="POST":
        tbl_city.objects.create(district_id=tbl_district.objects.get(id=request.POST.get("sel_district")),
        city_name=request.POST.get("txtcity"))
        return redirect("Admin:City")
    else:
        return render(request,'Admin/City.html',{'district':dis,'city':city})
def delcity(request,cid):
    tbl_city.objects.get(id=cid).delete()
    return redirect("Admin:City")
def editcity(request,cid):
    dis=tbl_district.objects.all()
    city=tbl_city.objects.get(id=cid)
    if request.method=="POST":
        city.city_name=request.POST.get("txtcity")
        city.district_id=tbl_district.objects.get(id=request.POST.get("sel_district"))
        city.save()
        return redirect("Admin:City")
    else:
        return render(request,'Admin/City.html',{'editcity':city,'district':dis})

#Place
def Place(request):
    dis=tbl_district.objects.all()
    place=tbl_place.objects.all()
    if request.method=="POST":
        city=tbl_city.objects.get(id=request.POST.get("sel_city"))
        tbl_place.objects.create(city_id=city,place_name=request.POST.get("txtplace"))
        return redirect("Admin:Place")
    else:
        return render(request,'Admin/Place.html',{'district':dis,'place':place})
def delplace(request,pid):
    tbl_place.objects.get(id=pid).delete()
    return redirect("Admin:Place")
def editplace(request,pid):
    dis=tbl_district.objects.all()
    place=tbl_place.objects.get(id=pid)
    if request.method=="POST":
        place.place_name=request.POST.get("txtplace")
        place.district_id=tbl_district.objects.get(id=request.POST.get("sel_district"))
        place.save()
        return redirect("Admin:Place")
    else:
        return render(request,'Admin/Place.html',{'places':place,'district':dis})


#Distributor Verification
def Distributorverification(request):
    distributorverification=tbl_distributor.objects.filter(distributor_status=0)
    return render(request,'Admin/Distributorverification.html',{'distributorverification':distributorverification})
def Accept(request,aid):
    accept=tbl_distributor.objects.get(id=aid)
    accept.distributor_status=1
    accept.save()
    return  redirect("Admin:Distributorverification")
def Reject(request,rid):
    reject=tbl_distributor.objects.get(id=rid)
    reject.distributor_status=2
    reject.save()
    return redirect("Admin:Distributorverification")
def Viewaccepted(request):
    accept=tbl_distributor.objects.filter(distributor_status=1)
    return render(request,'Admin/Accepteddistributor.html',{'accept':accept})
def Viewrejected(request):
    reject=tbl_distributor.objects.filter(distributor_status=2)
    return render(request,'Admin/Rejecteddistributor.html',{'reject':reject})



#Deliveryboy Verification
def Deliveryboyverification(request):
    deliveryboyverification=tbl_deliveryboy.objects.filter(deliveryboy_status=0)
    return render(request,'Admin/Deliveryboyverification.html',{'deliveryboyverification':deliveryboyverification})
def DeliveryboyAccept(request,dbaid):
    accept=tbl_deliveryboy.objects.get(id=dbaid)
    accept.deliveryboy_status=1
    accept.save()
    return redirect("Admin:Deliveryboyverification")
def DeliveryboyReject(request,dbrid):
    reject=tbl_deliveryboy.objects.get(id=dbrid)
    reject.deliveryboy_status=2
    reject.save()
    return redirect("Admin:Deliveryboyverification")
def Accepteddeliveryboy(request):
    accept=tbl_deliveryboy.objects.filter(deliveryboy_status=1)
    return render(request,'Admin/Accepteddeliveryboy.html',{'accept':accept})
def Rejecteddeliveryboy(request):
    reject=tbl_deliveryboy.objects.filter(deliveryboy_status=2)
    return render(request,'Admin/Rejecteddeliveryboy.html',{'reject':reject})

#View Com
def Viewcomplaint(request):
    complaint=tbl_complaint.objects.all()
    return render(request,'Admin/Viewcomplaint.html',{'complaint':complaint})

#reply complaint
def Reply(request,rid):
    replycontent=tbl_complaint.objects.get(id=rid)
    if request.method=="POST":
        replycontent.complaint_reply=request.POST.get('txtreply')
        replycontent.complaint_status=1
        replycontent.save()
        return redirect('Admin:Viewcomplaint')
    else:
        return render(request,'Admin/Reply.html')

#feedback view
def ViewFeedback(request):
    viewfeedback=tbl_feedback.objects.all()
    return render(request,'Admin/Viewfeedback.html',{'viewfeedback':viewfeedback})

#report genertaion
def Report(request):
    if request.method=="POST":
        from_date=request.POST.get('txt_from')
        to_date=request.POST.get('txt_to')
        btn=request.POST.get('submit')
        report=tbl_cart.objects.filter(booking_idfk__booking_date__gte=from_date,booking_idfk__booking_date__lte=to_date)
        return render(request,'Admin/Report.html',{'report':report})
    else:
        return render(request,'Admin/Report.html')
