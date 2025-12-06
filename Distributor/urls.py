from django.urls import path
from Distributor import views
app_name="Distributor"
urlpatterns = [
    path('DistributorHomepage/',views.DistributorHomepage,name="DistributorHomepage"),
    path('DistributorMyprofile/',views.DistributorMyprofile,name="DistributorMyprofile"),
    path('DistributorEditprofile/',views.DistributorEditprofile,name="DistributorEditprofile"),
    path('Changepassword/',views.Changepassword,name="Changepassword"),

    path('Product/',views.Product,name="Product"),
    path('AjaxSubcategory/',views.AjaxSubcategory,name="AjaxSubcategory"),
    path('Ajaxtypesize/',views.Ajaxtypesize,name="Ajaxtypesize"),
     path('Ajaxbrand/',views.Ajaxbrand,name="Ajaxbrand"),
    path('delproduct/<int:pid>',views.delproduct,name="delproduct"),

    path('Addstock/<int:pid>',views.Addstock,name="Addstock"),

    path('Feedback/',views.Feedback,name="Feedback"),

    path('Viewbooking/',views.Viewbooking,name="Viewbooking"),

    path('Packed/<int:pid>',views.Packed,name="Packed"),
    
    path('Ship/<int:sid>',views.Ship,name="Ship"),

    path('Logout/',views.Logout,name="Logout"),


]