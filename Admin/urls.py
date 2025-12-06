from django.urls import path
from Admin import views
app_name="Admin"
urlpatterns = [
    path('District/',views.District,name="District"),
    path('deldistrict/<int:did>',views.deldistrict,name="deldistrict"),
    path('editdistrict/<int:did>',views.editdistrict,name="editdistrict"),

    path('Category/',views.Category,name="Category"),
    path('delcategory/<int:cid>',views.delcategory,name="delcategory"),
    path('editcategory/<int:cid>',views.editcategory,name="editcategory"),

    path('Subcategory/',views.Subcategory,name="Subcategory"),
    path('delsubcategory/<int:sid>',views.delsubcategory,name="delsubcategory"),
    path('editsubcategory/<int:sid>',views.editsubcategory,name="editsubcategory"),

    path('Brand/',views.Brand,name="Brand"),
    path('delbrand/<int:bid>',views.delbrand,name="delbrand"),
    path('editbrand/<int:bid>',views.editbrand,name="editbrand"),
    path('Ajaxtypesize/',views.Ajaxtypesize,name="Ajaxtypesize"),

    path('Typesize/',views.Typesize,name="Typesize"),
    path('deltypesize/<int:tid>',views.deltypesize,name="deltypesize"),
    path('edittypesize/<int:tid>',views.edittypesize,name="edittypesize"),
    path('Ajaxsubcategory/',views.Ajaxsubcategory,name="Ajaxsubcategory"),

    # path('Department/',views.Department,name="Department"),

    path('Registration/',views.Registration,name="Registration"),
    path('delregistration/<int:rid>',views.delregistration,name="delregistration"),
    path('editregistration/<int:rid>',views.editregistration,name="editregistration"),

    path('Place/',views.Place,name="Place"),
    path('delpalce/<int:pid>',views.delplace,name="delplace"),
    path('editplace/<int:pid>',views.editplace,name="editplace"),
    path('Ajaxcity/',views.Ajaxcity,name="Ajaxcity"),

    path('Homepage/',views.AdminHomepage,name="AdminHomepage"),

    path('City/',views.City,name="City"),
    path('delcity/<int:cid>',views.delcity,name="delcity"),
    path('editcity/<int:cid>',views.editcity,name="editcity"),

    path('Distributorverification/',views.Distributorverification,name="Distributorverification"),
    path('Accept/<int:aid>',views.Accept,name="Accept"),
    path('Reject/<int:rid>',views.Reject,name="Reject"),
    path('Viewaccpeted/',views.Viewaccepted,name='Viewaccepted'),
    path('Viewrejected/',views.Viewrejected,name='Viewrejected'),

    path('Deliveryboyverification/',views.Deliveryboyverification,name="Deliveryboyverification"),
    path('DeliveryboyAccept/<int:dbaid>',views.DeliveryboyAccept,name="DeliveryboyAccept"),
    path('DeliveryboyReject/<int:dbrid>',views.DeliveryboyReject,name="DeliveryboyReject"),
    path('Accepteddeliveryboy/',views.Accepteddeliveryboy,name='Accepteddeliveryboy'),
    path('Rejecteddeliveryboy/',views.Rejecteddeliveryboy,name='Rejecteddeliveryboy'),

    path('Viewcomplaint/',views.Viewcomplaint,name="Viewcomplaint"),

    path('Reply/<int:rid>',views.Reply,name="Reply"),

    path('ViewFeedback/',views.ViewFeedback,name="ViewFeedback"),

    path('Report/',views.Report,name="Report"),

    path('Logout/',views.Logout,name="Logout"),


]