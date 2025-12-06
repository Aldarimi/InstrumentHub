from django.urls import path
from User import views
app_name="User"
urlpatterns = [
    path('UserHomepage/',views.UserHomepage,name="UserHomepage"),
    path('UserMyprofile/',views.UserMyprofile,name="UserMyprofile"),
    path('Changepassword/',views.Changepassword,name="Changepassword"),
    path('UserEditprofile/',views.UserEditprofile,name="UserEditprofile"),

    path('Viewproduct/',views.Viewproduct,name="Viewproduct"),
    path('AjaxSubcategory/',views.AjaxSubcategory,name="AjaxSubcategory"),
    path('Ajaxtypesize/',views.Ajaxtypesize,name="Ajaxtypesize"),

    path('Complaint/<int:did>',views.Complaint,name="Complaint"),

    path('delcomplaint/<int:cid>/<int:did>',views.delcomplaint,name="delcomplaint"),

    path('Feedback/',views.Feedback,name="Feedback"),

    path('Addtocart/<int:pid>',views.addtocart,name="addtocart"),
    path('Mycart/',views.Mycart,name="Mycart"),
    path("DelCart/<int:did>", views.DelCart,name="delcart"),
    path("CartQty/", views.CartQty,name="cartqty"),

    path("Productpayment/", views.Productpayment,name="Productpayment"),
    path('Loader/',views.Loader, name='Loader'),
    path('Paymentsuccess/',views.Paymentsuccess, name='Paymentsuccess'),   

    path('Viewbooking/',views.Viewbooking,name="Viewbooking"),
    path('Mybooking/<int:bid>',views.Mybooking,name="Mybooking"),
    path('Tracking/',views.Tracking,name="Tracking"),
    path('Cancel/<int:cid>',views.Cancel,name="Cancel"),

    path('Rating/<int:rid>',views.Rating,name="Rating"),
    path('ajaxstar/',views.ajaxstar,name="ajaxstar"),
    path('starrating/',views.starrating,name="starrating"),

    path('UserHeader/',views.UserHeader,name="UserHeader"),

    path('get-cart-count/', views.get_cart_count, name='get_cart_count'),

    path('get_product_suggestions/',views.get_product_suggestions, name='get_product_suggestions'),

    path('Logout/',views.Logout,name="Logout"),



]