from django.urls import path
from Guest import views
app_name="Guest"
urlpatterns = [
    
    path('NewUser/',views.NewUser,name="NewUser"),
    path('Ajaxplace/',views.Ajaxplace,name="Ajaxplace"),
    path('Ajaxcity/',views.Ajaxcity,name="Ajaxcity"),


    path('Login/',views.Login,name="Login"),

    path('NewDistributor/',views.NewDistributor,name="NewDistributor"),

    path('NewDeliveryboy/',views.NewDeliveryboy,name="NewDeliveryboy"),

    path('',views.Index,name="Index"),

    # path('ForgotPassword/',views.ForgotPassword,name="ForgotPassword"),
    # path('OTP/',views.OTP,name="OTP"),
    # path('NewPassword/',views.NewPassword,name="NewPassword"),
    # path('get_country_codes/',views.get_country_codes,name="get_country_codes"),
]