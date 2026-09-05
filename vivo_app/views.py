from django.shortcuts import render, redirect
from django.http import JsonResponse
from .models import Order 




def vivo (request):
    return render(request,"vivo/project.html")

def home (request):
    return render(request,"vivo/project2.html")

def shop(request):
    return render(request, "vivo/shop.html")

def smartphone(request):
    return render(request, "vivo/smartphone.html")


# order page
def order(request):
    return render(request, "vivo/order.html")

def success(request):
    return render(request, "vivo/placeorder.html")

def one(request):
    return render(request, "vivo/order1.html")  

def orderpage2(request):
    return render(request, "vivo/orderpage1.html")

def orderpage3(request):
    return render(request,"vivo/orderpage2.html")

def orderpage4(request):
    return render(request, "vivo/orderpage3.html")

def orderpage51(request):
    return render(request, "vivo/orderpage4.html")

def orderpage5(request):
    return render(request, "vivo/orderpage5.html")

def orderpage6(request):
    return render(request, "vivo/orderpage6.html")

def single(request):
    return render(request, "vivo/single.html")

def single2(request):
    return render(request, "vivo/single2.html")

def single3(request):
    return render(request, "vivo/single3.html")

def single4(request):
    return render(request, "vivo/single4.html")

def single5(request):
    return render(request, "vivo/single5.html")

def single6(request):
    return render(request, "vivo/single6.html")

def singlepage(request):
    return render(request, "vivo/singlepage.html")

def singlepage2(request):
    return render(request, "vivo/singlepage2.html")

def singlepage3(request):
    return render(request, "vivo/singlepage3.html")

def singlepage4(request):
    return render(request, "vivo/singlepage4.html")

def singlepage5(request):
    return render(request, "vivo/singlepage5.html")

def singlepage6(request):
    return render(request, "vivo/singlepage6.html")

def wallpaper(request):
    return render(request, "vivo/newscreen.html")

def new(request):
    return render(request, "vivo/new.html")

def charger(request):
    return render(request, "vivo/chargerhome.html")

def charger2(request):
    return render(request, "vivo/chargerpage2.html")

def bluhome(request):
    return render(request, "vivo/bluhome.html")

def blupage(request):
    return render(request, "vivo/blupage.html")

def headhome(request):
    return render(request, "vivo/headhome.html")

def headpage(request):
    return render(request, "vivo/headpage.html")

def unitshome(request):
    return render(request, "vivo/unitshome.html")

def unitspage(request):
    return render(request, "vivo/unitspage.html")

def datacablehome(request):
    return render(request, "vivo/datacablehome.html")

def datacablepage(request):
    return render(request, "vivo/datacablepage.html")

def phonehome1(request):
    return render(request, "vivo/phonehome1.html")

def phonepage1(request):
    return render(request, "vivo/phonepage1.html")

def phonehome2(request):
    return render(request, "vivo/phonehome2.html")

def phonepage2(request):
    return render(request, "vivo/phonepage2.html")

def phonehome3(request):
    return render(request, "vivo/phonehome3.html")

def phonepage3(request):
    return render(request, "vivo/phonepage3.html")

def lasthome(request):
    return render(request, "vivo/lasthome.html")

def lastpage1(request):
    return render(request, "vivo/lastpage1.html")
    
def lasthome2(request):
    return render(request, "vivo/lasthome2.html")

def lastpage2(request):
    return render(request, "vivo/lastpage2.html")

def lasthome3(request):
    return render(request, "vivo/lasthome3.html")

def lastpage3(request):
    return render(request, "vivo/lastpage3.html")

def lasthome4(request):
    return render(request, "vivo/lasthome4.html")

def lastpage4(request):
    return render(request, "vivo/lastpage4.html")

def lasthome5(request):
    return render(request, "vivo/lasthome5.html")

def lastpage5(request):
    return render(request, "vivo/lastpage5.html")

def lasthome6(request):
    return render(request, "vivo/lasthome6.html")

def lastpage6(request):
    return render(request, "vivo/lastpage6.html")

def lasthome7(request):
    return render(request, "vivo/lasthome7.html")

def lastpage7(request):
    return render(request, "vivo/lastpage7.html")

def lasthome8(request):
    return render(request, "vivo/lasthome8.html")

def lastpage8(request):
    return render(request, "vivo/lastpage8.html")

def lasthome9(request):
    return render(request, "vivo/lasthome9.html")

def lastpage9(request):
    return render(request, "vivo/lastpage9.html")

def firsthome(request):
    return render(request, "vivo/firsthome.html")

def firsthome1(request):
    return render(request, "vivo/firsthome1.html")

def firsthome2(request):
    return render(request, "vivo/firsthome2.html")

def firsthome3(request):
    return render(request, "vivo/firsthome3.html")

def firsthome4(request):
    return render(request, "vivo/firsthome4.html")

def action(request):
    return render(request, "vivo/action.html")

def shophome1(request):
    return render(request, "vivo/shophome1.html")

def shophome2(request):
    return render(request, "vivo/shophome2.html")

def shophome3(request):
    return render(request, "vivo/shophome3.html")

def shophome4(request):
    return render(request, "vivo/shophome4.html")

def shophome5(request):
    return render(request, "vivo/shophome5.html")

def shophome6(request):
    return render(request, "vivo/shophome6.html")

def shophome7(request):
    return render(request, "vivo/shophome7.html")

def shophome8(request):
    return render(request, "vivo/shophome8.html")

def shophome9(request):
    return render(request, "vivo/shophome9.html")

def shophome10(request):
    return render(request, "vivo/shophome10.html")

def shophome11(request):
    return render(request, "vivo/shophome11.html")

def shophome12(request):
    return render(request, "vivo/shophome12.html")

def shophome13(request):
    return render(request, "vivo/shophome13.html")

def shophome14(request):
    return render(request, "vivo/shophome14.html")

def shophome15(request):
    return render(request, "vivo/shophome15.html")

def shophome16(request):
    return render(request, "vivo/shophome16.html")

def shophome17(request):
    return render(request, "vivo/shophome17.html")

def shophome18(request):
    return render(request, "vivo/shophome18.html")


def shophome19(request):
    return render(request, "vivo/shophome19.html")

def shophome20(request):
    return render(request, "vivo/shophome20.html")

def os(request):
    return render(request, "vivo/os.html")

def new(request):
    return render(request,"vivo/newpage.html")    


def place_order(request):
    if request.method == "POST":
        print(request.POST)
        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        qty = request.POST.get("qty")
        address = request.POST.get('address')


        Order.objects.create(
            name=name,
            email=email,
            phone=phone,
            qty=qty,
            address=address,
        )

        print(name, email, phone, qty , address)

        return redirect("success")

    return redirect("order")




from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login

def signup(request):
    if request.method == "POST":
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password1']
        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )
        return redirect('login')
    # return render(request, 'signup.html')
    return render(request, 'vivo/signup.html')


def login_view(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(
            request,
            username=username,
            password=password
        )
        if user:
            login(request, user)
            return redirect('home')
    # return render(request, 'login.html')
    return render(request, 'vivo/login.html')




def order_api(request):
    orders = Order.objects.all()

    data = []

    for order in orders:
        data.append({
            "id": order.id,
            "name": order.name,
            "email": order.email,
            "phone": order.phone,
            "qty": order.qty,
            "address": order.address
        })

    return JsonResponse(data, safe=False)

