from django.urls import path
from Deliveryboy import views
app_name="Deliveryboy"
urlpatterns = [
    path('DeliveryboyHomepage/',views.DeliveryboyHomepage,name="DeliveryboyHomepage"),
    path('DeliveryboyMyprofile/',views.DeliveryboyMyprofile,name="DeliveryboyMyprofile"),
    path('DeliveryboyEditprofile/',views.DeliveryboyEditprofile,name="DeliveryboyEditprofile"),
    path('DeliveryboyChangepassword/',views.DeliveryboyChangepassword,name="DeliveryboyChangepassword"),

    path('Vieworders/',views.Vieworders,name="Vieworders"),
    path('Collectorders/<int:cid>',views.Collectorders,name="Collectorders"),
    path('Myorder/',views.Myorder,name="Myorder"),
    path('Deliveryorder/<int:did>',views.Deliveryorder,name="Deliveryorder"),
    path('Delivery/',views.Delivery,name="Delivery"),

    path('Logout/',views.Logout,name="Logout"),

]