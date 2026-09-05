from django.urls import path
from vivo_app import views
from django.urls import path
from . import views

urlpatterns = [
    path("project",views.vivo,name="project"),
    path("home/",views.home,name="home"),
    path("shop/", views.shop, name="shop"),
    path("smartphone/", views.smartphone, name="smartphone"),
    path("order/", views.order, name="order"), 
    path("place/", views.place_order, name="place_order"), 
    path("success/", views.success, name="success"),
    path("one/",views.one,name="order1"),
    path("order2/", views.orderpage2, name="order2"),
    path("order3/",views.orderpage3,name="order3"),
    path("order4/",views.orderpage51,name="order4"),
    path("order5/",views.orderpage5,name="order5"),
    path("order6/",views.orderpage6,name="order6"),
    path("single/", views.single, name="single"),
    path("single2/", views.single2, name="single2"),
    path("single3/", views.single3, name="single3"),
    path("single4/", views.single4, name="single4"),
    path("single5/", views.single5, name="single5"),
    path("single6/", views.single6, name="single6"),
    path("singlepage/", views.singlepage, name="singlepage"),
    path("singlepage2/", views.singlepage2, name="singlepage2"),
    path("singlepage3/", views.singlepage3, name="singlepage3"),
    path("singlepage4/", views.singlepage4, name="singlepage4"),
    path("singlepage5/", views.singlepage5, name="singlepage5"),
    path("singlepage6/", views.singlepage6, name="singlepage6"),
    path("wallpaper/", views.wallpaper, name="wallpaper"),
    path("new/", views.new, name="new"),
    path("charger/", views.charger,name="charger"),
    path("charger2/", views.charger2,name="charger2"),   
    path("bluhome/", views.bluhome,name="bluhome"), 
    path("blupage/", views.blupage,name="blupage"), 
    path("headhome/", views.headhome,name="headhome"),  
    path("headpage/", views.headpage,name="headpage"),    
    path("unitshome/", views.unitshome, name="unitshome"),
    path("unitspage/", views.unitspage, name="unitspage"),
    path("datacablehome/", views.datacablehome, name="datacablehome"),
    path("datacablepage/", views.datacablepage, name="datacablepage"),
    path("phonehome1/", views.phonehome1, name="phonehome1"),
    path("phonepage1/", views.phonepage1, name="phonepage1"),
    path("phonehome2/", views.phonehome2, name="phonehome2"),
    path("phonepage2/", views.phonepage2, name="phonepage2"),
    path("phonehome3/", views.phonehome3, name="phonehome3"),
    path("phonepage3/", views.phonepage3, name="phonepage3"),
    path("lasthome/", views.lasthome, name="lasthome"),
    path("lastpage1/", views.lastpage1, name="lastpage1"),
    path("lasthome2/", views.lasthome2, name="lasthome2"),
    path("lastpage2/", views.lastpage2, name="lastpage2"),
    path("lasthome3/", views.lasthome3, name="lasthome3"),
    path("lastpage3/", views.lastpage3, name="lastpage3"),
    path("lasthome4/", views.lasthome4, name="lasthome4"),
    path("lastpage4/", views.lastpage4, name="lastpage4"),
    path("lasthome5/", views.lasthome5, name="lasthome5"),
    path("lastpage5/", views.lastpage5, name="lastpage5"),
    path("lasthome6/", views.lasthome6, name="lasthome6"),
    path("lastpage6/", views.lastpage6, name="lastpage6"),
    path("lasthome7/", views.lasthome7, name="lasthome7"),
    path("lastpage7/", views.lastpage7, name="lastpage7"),
    path("lasthome8/", views.lasthome8, name="lasthome8"),
    path("lastpage8/", views.lastpage8, name="lastpage8"),
    path("lasthome9/", views.lasthome9, name="lasthome9"),
    path("lastpage9/", views.lastpage9, name="lastpage9"),
    path("firsthome/", views.firsthome, name="firsthome"),
    path("firsthome1/", views.firsthome1, name="firsthome1"),
    path("firsthome2/", views.firsthome2, name="firsthome2"),
    path("firsthome3/", views.firsthome3, name="firsthome3"),
    path("firsthome4/", views.firsthome4, name="firsthome4"),
    path("action/", views.action, name="action"),
    path("shophome1/", views.shophome1, name="shophome1"),
    path("shophome2/", views.shophome2, name="shophome2"),
    path("shophome3/", views.shophome3, name="shophome3"),
    path("shophome4/", views.shophome4, name="shophome4"),
    path("shophome5/", views.shophome5, name="shophome5"),
    path("shophome6/", views.shophome6, name="shophome6"),
    path("shophome7/", views.shophome7, name="shophome7"),
    path("shophome8/", views.shophome8, name="shophome8"),
    path("shophome9/", views.shophome9, name="shophome9"),
    path("shophome10/", views.shophome10, name="shophome10"),
    path("shophome11/", views.shophome11, name="shophome11"),
    path("shophome12/", views.shophome12, name="shophome12"),
    path("shophome13/", views.shophome13, name="shophome13"),
    path("shophome14/", views.shophome14, name="shophome14"),
    path("shophome15/", views.shophome15, name="shophome15"),
    path("shophome16/", views.shophome16, name="shophome16"),
    path("shophome17/", views.shophome17, name="shophome17"),
    path("shophome18/", views.shophome18, name="shophome18"),
    path("shophome19/", views.shophome19, name="shophome19"),
    path("shophome20/", views.shophome20, name="shophome20"),
    path("os/", views.os, name="os"),
    path("new/", views.new, name="new"),
   path("signup/", views.signup, name="signup"),
   path("", views.login_view, name="login"),
   
   
   
   
   path("api/orders/", views.order_api, name="order_api"),
   

   

    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
       
      
     
      
      
    
    
]
