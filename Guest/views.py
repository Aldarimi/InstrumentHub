from django.shortcuts import render,redirect
from Guest.models import *
from Admin.models import *

# import random
# from django.core.mail import send_mail
# from django.conf import settings
# from django.contrib import messages

# # import requests
# from django.http import JsonResponse
# from django.views.decorators.http import require_GET
# Create your views here.

#User Registration
def NewUser(request):
    district=tbl_district.objects.all()
    place=tbl_place.objects.all()
    if request.method=="POST":
        name=request.POST.get('txtname')
        gender=request.POST.get('sel_gender')
        contact = request.POST.get("txtcontact")
        email=request.POST.get('txtemail')
        place_id=tbl_place.objects.get(id=request.POST.get("sel_place"))
        password=request.POST.get('txtpassword')
        confirm=request.POST.get('txtconfirm')
        address=request.POST.get('txtaddress')
        photo=request.FILES.get('txtphoto')
        proof=request.FILES.get('txtproof')
        btn=request.POST.get('btnsubmit')
        usercount=tbl_user.objects.filter(user_email=email).count()
        if usercount>0: 
            return render(request,'Guest/NewUser.html',{'msg':'Email already existing'})
        else:
            tbl_user.objects.create(user_name=name,user_email=email,user_contact=contact,user_address=address,place_idfk=place_id,user_password=password,user_gender=gender,user_photo=photo,user_proof=proof)
            return redirect("Guest:Login")
    else:
        return render(request,'Guest/NewUser.html',{'district':district,'place':place})
def Ajaxplace(request):
    dist_id=request.GET.get("did")
    place_id=tbl_place.objects.filter(city_id=dist_id)
    return render(request,"Guest/Ajaxplace.html",{"place_id":place_id})

def Ajaxcity(request):
    dist_id=request.GET.get("did")
    city_id=tbl_city.objects.filter(district_id=dist_id)
    return render(request,"Guest/Ajaxcity.html",{"city_id":city_id})

#Login
def Login(request):
    if request.method=="POST":
        email=request.POST.get('txtemail')
        password=request.POST.get('txtpassword')
        admincount=tbl_admin.objects.filter(admin_email=email,admin_password=password).count()
        usercount=tbl_user.objects.filter(user_email=email,user_password=password).count()
        distributorcount=tbl_distributor.objects.filter(distributor_email=email,distributor_password=password).count()
        deliveryboycount=tbl_deliveryboy.objects.filter(deliveryboy_email=email,deliveryboy_password=password).count()
        if  admincount>0:
            admin=tbl_admin.objects.get(admin_email=email,admin_password=password)
            request.session["aid"]=admin.id
            return redirect("Admin:AdminHomepage")
        elif usercount>0:
            user=tbl_user.objects.get(user_email=email,user_password=password)
            request.session["uid"]=user.id
            return redirect("User:UserHomepage")

        elif distributorcount>0:
            distributor=tbl_distributor.objects.get(distributor_email=email,distributor_password=password)

            if distributor.distributor_status == 1:
                request.session["distributor_id"]=distributor.id
                return redirect("Distributor:DistributorHomepage")
            elif distributor.distributor_status == 2:
                return render(request,'Guest/Login.html',{'msg':'Registration Rejected'})
            else:
                return render(request,'Guest/Login.html',{'msg':'Registration Pending'})

        elif deliveryboycount>0:
            deliveryboy=tbl_deliveryboy.objects.get(deliveryboy_email=email,deliveryboy_password=password)
            if deliveryboy.deliveryboy_status == 1:
                request.session["deliveryboy_id"]=deliveryboy.id
                request.session['city_id']=deliveryboy.city_idfk.id
                return redirect("Deliveryboy:DeliveryboyHomepage")
            elif deliveryboy.deliveryboy_status == 2:
                 return render(request,'Guest/Login.html',{'msg':'Registration Rejected'})
            else:
                return render(request,'Guest/Login.html',{'msg':'Registration Pending'})

        else:
            return render(request,'Guest/Login.html',{'msg':'Invalid'})
    else:
        return render(request,'Guest/Login.html')

#Distributor Registration
def NewDistributor(request):
    district=tbl_district.objects.all()
    place=tbl_place.objects.all()
    if request.method=="POST":
        name=request.POST.get('txtname')
        email=request.POST.get('txtemail')
        contact = request.POST.get("txtcontact")
        password=request.POST.get('txtpassword')
        proof=request.FILES.get('txtproof')
        photo=request.FILES.get('txtphoto')
        place_id=tbl_place.objects.get(id=request.POST.get("sel_place"))
        btn=request.POST.get('btnsubmit')
        emailcount=tbl_distributor.objects.filter(distributor_email=email).count()
        if emailcount>0:
            return render(request,'Guest/Distributor.html',{'msg':'Email already existing'})
        else:
            tbl_distributor.objects.create(distributor_name=name,distributor_email=email,distributor_password=password,distributor_contact=contact,distributor_proof=proof,distributor_photo=photo,place_idfk=place_id)
            return redirect("Guest:Login")
    else:
        return render(request,'Guest/Distributor.html',{'district':district,'place':place})


#Deliveryboy Registration
def NewDeliveryboy(request):
    district=tbl_district.objects.all()
    city=tbl_city.objects.all()
    if request.method=="POST":
        name=request.POST.get('txtname')
        email=request.POST.get('txtemail')
        password=request.POST.get('txtpassword')
        contact = request.POST.get("txtcontact")
        country_code = request.POST.get("country_code")
        full_contact = f"{country_code}{contact}"
        proof=request.FILES.get('txtproof')
        photo=request.FILES.get('txtphoto')
        city_id=tbl_city.objects.get(id=request.POST.get("sel_city"))
        btn=request.POST.get('btnsubmit')
        emailcount=tbl_deliveryboy.objects.filter(deliveryboy_email=email).count()
        if emailcount>0:
            return render(request,'Guest/Deliveryboy.html',{'msg':'Email already existing'})
        else:
            tbl_deliveryboy.objects.create(deliveryboy_name=name,deliveryboy_email=email,deliveryboy_password=password,deliveryboy_contact=full_contact,deliveryboy_proof=proof,deliveryboy_photo=photo,city_idfk=city_id)
            return redirect("Guest:Login")
    else:
        return render(request,'Guest/Deliveryboy.html',{'district':district,'city':city})

#Index page
def Index(request):
    return render(request,'Guest/index.html')

#forgot password
# def ForgotPassword(request):
#     if request.method == "POST":
#         email = request.POST.get("txt_email")
#         user = tbl_user.objects.get(user_email=email)
#         otp = random.randint(111111,999999)
#         request.session["otp"] = otp
#         request.session["fid"] = user.id
#         send_mail(
#             'Forgot password OTP', #subject
#             "\rHello \r" + str(otp) +"\n This is the OTP to reset ur password.\n If you didn't ask to reset your password, you can ignore this email. \r\n Thanks. \r\n Your D MARKET team.",#body
#             settings.EMAIL_HOST_USER,
#             [email],
#         )
#         return render(request,"Guest/Forgotpassword.html",{"msg":email})
#     else:
#         return render(request,"Guest/Forgotpassword.html")

# #otp generation
# def OTP(request):
#     if request.method == "POST":
#         inp_otp = int(request.POST.get("txt_otp"))
#         if inp_otp == request.session["otp"]:
#             return redirect("Guest:NewPassword")
#         else:
#             return render(request,"Guest/OTP.html",{"msg":"OTP Does not Matches..!!"})
#     else:
#         return render(request,"Guest/OTP.html")

# #new password
# def NewPassword(request):
#     if request.method == "POST":
#         user = tbl_user.objects.get(id=request.session["fid"])
#         if request.POST.get("txt_new_pass") == request.POST.get("txt_con_pass"):
#             user.user_password = request.POST.get("txt_con_pass")
#             user.save()
#             return render(request,"Guest/Newpassword.html",{"msg1":"Password Updated Sucessfully...."})
#         else:
#             return render(request,"Guest/Newpassword.html",{"msg":"Error in confirm password..!!!"})
#     else:
#         return render(request,"Guest/Newpassword.html")




# @require_GET
# def get_country_codes(request):
#     try:
#         response = requests.get("https://restcountries.com/v3.1/all")
#         response.raise_for_status()  # Raise an error for bad responses
#         countries = response.json()
        
#         country_codes = []
#         for country in sorted(countries, key=lambda x: x["name"]["common"]):
#             # Check if 'idd' exists and is a dictionary with 'root'
#             if "idd" in country and isinstance(country["idd"], dict) and "root" in country["idd"]:
#                 root = country["idd"]["root"]
#                 suffix = country["idd"]["suffixes"][0] if "suffixes" in country["idd"] and country["idd"]["suffixes"] else ""
#                 code = root + suffix
#                 flag_url = country["flags"]["png"]  # Flag URL
#                 country_codes.append({
#                     "name": country["name"]["common"],
#                     "code": code,
#                     "flag": flag_url
#                 })
        
#         return JsonResponse({"countries": country_codes})
#     except requests.RequestException as e:
#         return JsonResponse({"error": str(e)}, status=500)