from django.shortcuts import render
from .models import *
from django.db.models import Q
from django.views.decorators.csrf import csrf_exempt
import razorpay


# Create your views here.

def home(request):
    # --- SABSE IMPORTANT: Products ko IF condition se BAHAR rakhein ---
    # Taaki bina login ke bhi products dikhein
    products = Product.objects.filter(category='dairy') 

    user_id = request.session.get('user_id')
    userdata = None
    
    if user_id:
        # User ka data sirf login hone par fetch karein (Navbar ke liye)
        userdata = Admindata.objects.filter(id=user_id).first()

    # Context mein products hamesha bhejein
    return render(request, "home.html", {
        "products": products,  # Yeh hamesha pass hoga
        "userdata": userdata,
        "user_id": user_id
    })

def paan(request):
    # pan_product=Product.objects.all()
    return render(request,'paan.html')     #,{'pan_product':pan_product}


   

def cold(request):
    return render(request,'cold.html')

def baby(request):
    return render(request,'baby.html')

def pharma(request):
    return render(request,'pharma.html')

def aata(request):
    return render(request,'aata.html')

def dairy(request):
    return render(request,'dairy.html')



def adminpage(request):
    return render(request,'adminpage.html')


def login(request):
    
    if request.method=='POST':
        emailid="admin@gmail.com"
        psw="admin"
        admmin='aman'
        
        matchemail=request.POST.get('email')
        matchpass=request.POST.get('password')

        if matchemail==emailid and matchpass==psw:

            return render(request, 'adminpage.html',{'admmin':admmin})
        
        # else:
            
        #     return render(request,'login.html')

        if request.method =='POST':
            email=request.POST.get('email')
            passw=request.POST.get('password')
            user=Admindata.objects.filter(adminemail=email)

        if user:
            userdata=Admindata.objects.get(adminemail=email)
            pass1=userdata.adminpass
            print(userdata)
            print(pass1)
            if passw==pass1:
                request.session['user_id'] = userdata.id
                products = Product.objects.filter(category='dairy') # Ye line add karein
                return render(request, 'home.html', {
                  'userdata': userdata, 
                  'products': products # products ko render mein bhejein
                     })   #yeh userdata jo key value me pass kiya hai bo user profile ke liye hua hai 

            else:
                emailmsg='USER EMAIL AND PASSWORD DOES NOT MATCH'
                return render(request,'login.html',{'emailmsg':emailmsg})

    else:
        return render(request,'login.html')            


# data show karane ke liye 
# yeh admmin='jatin' yeh alldata,firstfive,lastfive btn par click karu to admin logout nhi ho iske liye use kiya hai 

def alldata(request):
    key=Admindata.objects.all()
    admmin='jatin'
    return render(request,'adminpage.html',{'key':key,'admmin':admmin})

def firstfive(request):
    key=Admindata.objects.all()[:5]
    admmin='jatin'
    return render(request,'adminpage.html',{'key':key,'admmin':admmin})

def lastfive(request):
    key=Admindata.objects.order_by('-id')[:5]
    admmin='jatin'
    return render(request,'adminpage.html',{'key':key,'admmin':admmin})  

# search box
def search(request):
    # yeh admmin='jatin' yeh search btn par click karu to admin logout nhi ho iske liye use kiya hai 
    admmin='jatin'      
    x=request.POST.get('search')
    searchdata=Admindata.objects.filter(Q(adminname__icontains=x)| Q(adminemail__icontains=x)| Q(admincontact__icontains=x)| Q(admindob__icontains=x)|Q(admingender__icontains=x))
    return render(request,'adminpage.html',{'key':searchdata, 'admmin':admmin ,'x':x})  



# edit and delete

def edit(request,pk):
    # yeh admmin='jatin' yeh edit btn par click karu to admin logout nhi ho iske liye use kiya hai 
    admmin='jatin' 
    data=Admindata.objects.get(id=pk)
    
    return render(request,'adminpage.html',{'data':data, 'admmin':admmin})

def aman(request,jatin):
    name=request.POST.get('name')
    email=request.POST.get('email')
    
    if request.method=='POST':
        afteredit=Admindata.objects.get(id=jatin)
        afteredit.adminname=name
        afteredit.adminemail=email
        afteredit.save()
        return render(request,'adminpage.html')

      

def delete(request,pk):
    
    delete_data=Admindata.objects.get(id=pk)
    delete_data.delete()
    return render(request,'adminpage.html')




def registration(request):
    return render(request,'registration.html')


def register(request):
    print(request.method)
    print(request.POST)


# yeh post ka data hai jo text containt hota hai 
    username=request.POST.get('username')
    email=request.POST.get('email')
    phone=request.POST.get('phone')
    dob=request.POST.get('dob')
    gender=request.POST.get('gender')
    password=request.POST.get('password')
    cpassword=request.POST.get('cpassword')

# getlist likhege jab ek se jyada data hoga jese btech mtech bsc etc
# yeh data ko alag alag karne ke liye print kiya hai 
    print(username,email,phone,dob,gender,password,cpassword)

    #unique value ke liye  
    user=Admindata.objects.filter(adminemail=email)
    if user:
        msg="Email is already exits"
        return render(request,'registration.html',{'key':msg})
    else:
        if  password == cpassword:
            Admindata.objects.create(adminname= username,adminemail=email,admincontact=phone,admindob=dob ,admingender=gender,adminpass=password)
            msg="Registration Done"
            return render(request,'login.html',{'msg':msg})
        else:
            msg="password does not match"   
            return render(request,'registration.html',{'key':msg}) 



#users page ke liye

def users(request,pk):
    userdata=Admindata.objects.get(id=pk)
    return render(request,'users.html',{'userdata':userdata})
def landing(request, pk):
    # 1. User ka data fetch karein (ID ke basis par)
    userdata = Admindata.objects.get(id=pk)
    
    # 2. Dairy products fetch karein (Yeh line missing thi!)
    products = Product.objects.filter(category='dairy') 
    
    # 3. Context mein products aur userdata dono bhejein
    return render(request, 'home.html', {
        'userdata': userdata,
        'products': products,  # <--- Ab dairy section dikhne lagega
        'user_id': pk
    })

def addlanding(request):
    admmin='jatin'
    return render(request,'home.html',{'admmin':admmin})



# add_product submit

# def addproduct(request):
#     if request.method=="POST":
#         Product.objects.create(
#             product_name=request.POST.get('product_name'),
#             product_price = request.POST.get('product_price'),
#             product_image=request.FILES.get('product_image')
#         )
#         return render(request,'adminpage.html')


# def addtocart(request,p_id):
#     product = Product.objects.get(id=p_id)

#     cart = request.session['cart',{}]

#     cart[str(p_id)]={
#         'product_id':p_id.id,
#         'product_name':p_id.product_name,
#         'product_price':p_id.product_price,
#         'product_image':p_id.product_image.url
#     }
#     request.session['cart']= cart

#     return render(request,'cart.html')


# def cart(request):
#     cart = request.session.get('cart')
#     return render(request,'cart.html',{'cart':cart})




# def product(request):
#     adddata=additem.objects.all().values()
#     return render(request,'add.html',{'adddate':adddata})


# def add(request):
#     return render(request,'add.html')










from django.shortcuts import render, redirect
from .models import *

from .models import *# Ensure models import hain

def fruits(request):
    # 1. Sabse pehle user_id session se nikalein
    user_id = request.session.get('user_id')
    
    # 2. User ka data fetch karein taaki profile name/img dikh sake
    userdata = None
    if user_id:
        try:
            userdata = Admindata.objects.get(id=user_id)
        except Admindata.DoesNotExist:
            userdata = None

    # 3. Fruits list fetch karein
    products = Fruits.objects.all()
    
    # 4. Cart count calculate karein (User-Specific)
    total_items = 0
    if user_id:
        cart_key = f'cart_{user_id}'
        cart = request.session.get(cart_key, {})
        if isinstance(cart, dict):
            total_items = sum(cart.values())

    # 5. Saara data template ko bhej dein
    return render(request, "fruits.html", {
        "products": products, 
        "total_items": total_items,
        "userdata": userdata  # Ye line profile dikhayegi
    })
from django.shortcuts import redirect

from django.shortcuts import render, redirect, get_object_or_404
from .models import *

# 1. Product add karne ke liye
from django.shortcuts import redirect

# views.py mein add_to_cart function
from django.shortcuts import redirect

from django.shortcuts import render, redirect, get_object_or_404
from .models import *
# def add_to_cart(request):
#     if request.method == "POST":
#         product_id = request.POST.get('product_id')
#         # Session se user_id uthaiye jo humne login mein save ki thi
#         user_id = request.session.get('user_id')
        
#         if not user_id:
#             # Agar user login nahi hai, toh login page par bhej dein
#             return redirect('home') 

#         # Har user ka apna alag cart key
#         cart_key = f'cart_{user_id}'
#         cart = request.session.get(cart_key, {})

#         # Sirf ID aur Quantity save karein
#         cart[str(product_id)] = cart.get(str(product_id), 0) + 1

#         request.session[cart_key] = cart
#         request.session.modified = True
        
#         print(f"User {user_id} added product {product_id}. Cart: {cart}")
#         return redirect(request.META.get('HTTP_REFERER', '/'))

# def card_page(request):
#     # 1. User ID session se lein
#     user_id = request.session.get('user_id')
    
#     # Agar user login nahi hai toh home par bhej dein
#     if not user_id:
#         return redirect('home')

#     # 2. Navbar ke liye User Data fetch karein
#     try:
#         userdata = Admindata.objects.get(id=user_id)
#     except Admindata.DoesNotExist:
#         userdata = None

#     # 3. User-Specific Cart fetch karein
#     cart_key = f'cart_{user_id}'
#     cart = request.session.get(cart_key, {})
    
#     items = []
#     total = 0
#     count = 0

#     # 4. Cart ke items process karein
#     for item_id, quantity in cart.items():
#         if str(item_id).isdigit():
#             try:
#                 product = Fruits.objects.get(id=int(item_id))
#                 subtotal = product.price * quantity
#                 total += subtotal
#                 count += quantity # Navbar aur bill dono ke liye
                
#                 items.append({
#                     'product': product,
#                     'quantity': quantity,
#                     'subtotal': subtotal
#                 })
#             except (Fruits.DoesNotExist, ValueError):
#                 continue

#     # 5. Context mein userdata aur count dono bhejye
#     return render(request, "cart.html", {
#         "data": items, 
#         "total": total, 
#         "count": count,      # Bill summary ke liye
#         "total_items": count, # Navbar ke liye (same as count)
#         "userdata": userdata  # Profile name dikhane ke liye
#     })
# def remove(request, pk):
#     # 1. Check karein kaunsa user login hai
#     user_id = request.session.get('user_id')
    
#     if user_id:
#         # 2. Us user ka specific cart key pakdein
#         cart_key = f'cart_{user_id}'
#         cart = request.session.get(cart_key, {})
        
#         pk_str = str(pk)
        
#         if pk_str in cart:
#             # Agar quantity 1 se zyada hai toh kam karein
#             if cart[pk_str] > 1:
#                 cart[pk_str] -= 1
#             else:
#                 # Agar sirf 1 hi bacha hai toh poora delete kar dein
#                 del cart[pk_str]
        
#         # 3. Session ko update karein
#         request.session[cart_key] = cart
#         request.session.modified = True
        
#     # Wapas cart page par redirect karein
#     return redirect('card_page')








def fruits(request):
    # 1. User ID session se lein
    user_id = request.session.get('user_id')
    
    # 2. User data fetch karein Profile ke liye
    userdata = None
    if user_id:
        try:
            userdata = Admindata.objects.get(id=user_id)
        except Admindata.DoesNotExist:
            userdata = None

    # 3. Fruits fetch karein (Sirf fruits category wale)
    # Note: Aapne pehle Fruits.objects.all() likha tha, ab Product use karein
    products = Product.objects.filter(category='fruits')
    
    # 4. Navbar ke liye Cart Count (User-Specific)
    total_items = 0
    if user_id:
        cart_key = f'cart_{user_id}'
        cart = request.session.get(cart_key, {})
        if isinstance(cart, dict):
            total_items = sum(cart.values())

    return render(request, "fruits.html", {
        "products": products, 
        "total_items": total_items,
        "userdata": userdata
    })

def cold(request):
    # 1. User data for Navbar
    user_id = request.session.get('user_id')
    userdata = None
    if user_id:
        userdata = Admindata.objects.filter(id=user_id).first()

    # 2. Filter only Cold Drinks
    # Make sure aapne Admin panel mein products ki category 'cold_drinks' rakhi ho
    products = Product.objects.filter(category='cold')

    # 3. Cart Count for Navbar
    total_items = 0
    if user_id:
        cart_key = f'cart_{user_id}'
        cart = request.session.get(cart_key, {})
        total_items = sum(cart.values()) if isinstance(cart, dict) else 0

    return render(request, "cold.html", {
        "products": products,
        "userdata": userdata,
        "total_items": total_items
    })

def snacks(request):
    # 1. User details for Navbar
    user_id = request.session.get('user_id')
    userdata = Admindata.objects.filter(id=user_id).first() if user_id else None

    # 2. Filter only Snacks category
    # Admin panel mein category ka naam 'snacks' hona chahiye
    products = Product.objects.filter(category='snacks')

    # 3. Cart Count for Navbar
    total_items = 0
    if user_id:
        cart_key = f'cart_{user_id}'
        cart = request.session.get(cart_key, {})
        total_items = sum(cart.values()) if isinstance(cart, dict) else 0

    return render(request, "snacks.html", {
        "products": products,
        "userdata": userdata,
        "total_items": total_items
    })

def baby(request):
    # Sirf Snacks filter karo
    data = Product.objects.filter(category='baby')
    return render(request, "baby.html", {"products": data})




# def add_to_cart(request):
#     if request.method == "POST":
#         product_id = request.POST.get('product_id')
#         user_id = request.session.get('user_id')
        
#         if not user_id:
#             return redirect('login_page') # Agar login nahi hai toh login bhej do

#         # Har user ka alag cart key
#         cart_key = f'cart_{user_id}'
#         cart = request.session.get(cart_key, {})

#         # Check karein ki product database mein hai ya nahi (Safety ke liye)
#         try:
#             from .models import Product # Naya model import karein
#             Product.objects.get(id=product_id)
            
#             # Agar mil gaya toh cart mein update karein
#             cart[product_id] = cart.get(product_id, 0) + 1
#             request.session[cart_key] = cart
#             request.session.modified = True
            
#         except Product.DoesNotExist:
#             pass # Agar ID galat hai toh kuch na karein

#         return redirect(request.META.get('HTTP_REFERER', '/'))

from django.contrib import messages # Messages dikhane ke liye

def add_to_cart(request):
    if request.method == "POST":
        user_id = request.session.get('user_id')
        
        # AGAR USER LOGIN NAHI HAI
        if not user_id:
            messages.info(request, "Pehle login karein!") # Pop-up message
            return redirect('login') 

        product_id = request.POST.get('product_id')
        cart_key = f'cart_{user_id}'
        cart = request.session.get(cart_key, {})

        # Baki ka logic wahi rahega...
        cart[product_id] = cart.get(product_id, 0) + 1
        request.session[cart_key] = cart
        request.session.modified = True

        return redirect(request.META.get('HTTP_REFERER', '/'))





def paan(request):
    user_id = request.session.get('user_id')
    userdata = Admindata.objects.filter(id=user_id).first() if user_id else None

    # Yahan 'pan' filter lagayenge
    products = Product.objects.filter(category='paan')

    total_items = 0
    if user_id:
        cart_key = f'cart_{user_id}'
        cart = request.session.get(cart_key, {})
        total_items = sum(cart.values()) if isinstance(cart, dict) else 0

    return render(request, "paan.html", {
        "products": products,
        "userdata": userdata,
        "total_items": total_items
    })

def pharma(request):
    user_id = request.session.get('user_id')
    userdata = Admindata.objects.filter(id=user_id).first() if user_id else None

    # Yahan 'pan' filter lagayenge
    products = Product.objects.filter(category='pharma')

    total_items = 0
    if user_id:
        cart_key = f'cart_{user_id}'
        cart = request.session.get(cart_key, {})
        total_items = sum(cart.values()) if isinstance(cart, dict) else 0

    return render(request, "pharma.html", {
        "products": products,
        "userdata": userdata,
        "total_items": total_items
    })


def baby(request):
    user_id = request.session.get('user_id')
    userdata = Admindata.objects.filter(id=user_id).first() if user_id else None

    # Yahan 'pan' filter lagayenge
    products = Product.objects.filter(category='baby')

    total_items = 0
    if user_id:
        cart_key = f'cart_{user_id}'
        cart = request.session.get(cart_key, {})
        total_items = sum(cart.values()) if isinstance(cart, dict) else 0

    return render(request, "baby.html", {
        "products": products,
        "userdata": userdata,
        "total_items": total_items
    })

def petcare(request):
    user_id = request.session.get('user_id')
    userdata = Admindata.objects.filter(id=user_id).first() if user_id else None

    # Yahan 'pan' filter lagayenge
    products = Product.objects.filter(category='petcare')

    total_items = 0
    if user_id:
        cart_key = f'cart_{user_id}'
        cart = request.session.get(cart_key, {})
        total_items = sum(cart.values()) if isinstance(cart, dict) else 0

    return render(request, "petcare.html", {
        "products": products,
        "userdata": userdata,
        "total_items": total_items
    })



def card_page(request):
    # 1. User ID session se lein
    user_id = request.session.get('user_id')
    
    # Agar user login nahi hai toh login par bhej dein
    if not user_id:
        return redirect('login_page')

    # 2. Navbar ke liye userdata fetch karein
    userdata = None
    try:
        userdata = Admindata.objects.get(id=user_id)
    except Admindata.DoesNotExist:
        userdata = None

    # 3. User-specific cart fetch karein
    cart_key = f'cart_{user_id}'
    cart = request.session.get(cart_key, {})
    
    items = []
    total = 0
    total_items = 0 # Navbar ke liye count

    for item_id, quantity in cart.items():
        try:
            # Apne naye Product model se data lein
            product = Product.objects.get(id=int(item_id))
            subtotal = product.price * quantity
            total += subtotal
            total_items += quantity # Total count calculate karein
            
            items.append({
                'product': product,
                'quantity': quantity,
                'subtotal': subtotal
            })
        except Product.DoesNotExist:
            continue

    # 4. Ye teeno cheezein bhejye: data (items), total (paisey), userdata aur total_items (navbar)
    return render(request, "cart.html", {
        "data": items, 
        "total": total,
        "userdata": userdata,      # User profile ke liye
        "total_items": total_items # Navbar items count ke liye
    })

# views.py mein function ka argument 'pk' hona chahiye
def remove(request, pk): 
    user_id = request.session.get('user_id')
    
    if user_id:
        cart_key = f'cart_{user_id}'
        cart = request.session.get(cart_key, {})
        
        # 'pk' ko string me convert karke search karein
        pid = str(pk) 
        
        if pid in cart:
            if cart[pid] > 1:
                cart[pid] -= 1
            else:
                del cart[pid]
        
        request.session[cart_key] = cart
        request.session.modified = True
        
    return redirect('card_page')




from django.db.models import Q

def search_products(request):
    query = request.GET.get('q', '').strip() # User ne jo search kiya
    user_id = request.session.get('user_id')
    
    # Navbar ke liye data (User aur Cart count)
    userdata = Admindata.objects.filter(id=user_id).first() if user_id else None
    cart_key = f'cart_{user_id}'
    total_items = sum(request.session.get(cart_key, {}).values()) if user_id else 0

    if query:
        # Blinkit logic: Name mein dhoondo YA Category mein dhoondo
        results = Product.objects.filter(
            Q(name__icontains=query) | Q(category__icontains=query)
        )
    else:
        results = Product.objects.none()

    return render(request, "search_results.html", {
        "products": results,
        "query": query,
        "userdata": userdata,
        "total_items": total_items
    })




def logout(request):
    request.session.flush()  # Ye session se user_id aur cart dono delete kar dega
    return redirect('home')  # Phir home page par bhej dega





# def payment(request):
#     if request.method=="POST":
#         # amount in paisa
#         base_amount = int(request.POST.get('total', 0)) * 100
        
#         client = razorpay.Client(auth=("rzp_test_pr99iascS1WRtU", "UTDIzPGwICnAssu3Q3lk7zUi"))
#         # create order
#         order_data = {"amount": base_amount, "currency": "INR", "receipt": "order_rcptid_11"}
#         payment = client.order.create(data=order_data)
#         print(payment)
        
#         product = Product1.objects.create(amount=base_amount, order_id=payment['id'])
        
#         cart = request.session.get('cart', [])
#         quantity = request.session.get('quantity', [])
#         alldata = []
#         total = 0
        
#         for idx, item_id in enumerate(cart):
#             data = Product1.objects.get(id=item_id)
#             qty = quantity[idx] if idx < len(quantity) else 1  # fallback to 1
#             total += data.price * qty
#             alldata.append({
#                 'id': data.id,
#                 'name': data.name,
#                 'description': data.description,
#                 'price': data.price,
#                 'quantity': qty,
#             })
        
#         return render(request, 'cart.html', {
#     'data': alldata,
#     'total': total,
#     'payment': payment,
#     'total_items': len(alldata)
# })

from django.contrib.auth.decorators import login_required

# @login_required(login_url='login') # Ye user ko logout hone se rokega aur session validate karega
# 


def payment(request):
    print("---------------------------------------")
    print(f"User before payment: {request.user}")
    print(f"Is Authenticated: {request.user.is_authenticated}")
    print("---------------------------------------")

    if request.method == "POST":
        total_amount = request.POST.get('total')
        if not total_amount:
            return redirect('cart') # Fix 1: Return something if total is missing

        amount = int(float(total_amount) * 100)
        
        client = razorpay.Client(auth=("rzp_test_pr99iascS1WRtU", "UTDIzPGwICnAssu3Q3lk7zUi"))

        payment_order = client.order.create({
            'amount': amount,
            'currency': 'INR',
            'payment_capture': '1'
        })

        Product1.objects.create(
            amount = total_amount,
            order_id = payment_order['id'],
            paid = False
        )

        return render(request, 'checkout.html', {
            'payment': payment_order,
            'total': total_amount
        })
    
    # Fix 2: Agar GET request ho toh redirect ya render karein
    return redirect('cart')
@csrf_exempt
def payment_status(request):
    if request.method == "POST":
        response = request.POST
        
        razorpay_data = {
            'razorpay_order_id': response.get('razorpay_order_id'),
            'razorpay_payment_id': response.get('razorpay_payment_id'),
            'razorpay_signature': response.get('razorpay_signature')
        }

        client = razorpay.Client(auth=("rzp_test_pr99iascS1WRtU", "UTDIzPGwICnAssu3Q3lk7zUi"))

        try:
            # Signature verify karein
            client.utility.verify_payment_signature(razorpay_data)
            
            # Ab ye line fail nahi hogi kyunki humne pehle save kar diya tha
            product = Product1.objects.get(order_id=response['razorpay_order_id'])
            product.razorpay_payment_id = response['razorpay_payment_id']
            product.paid = True
            product.save()
            
            return render(request, 'success.html', {'status': True})
            
        except Exception as e:
            print(f"DEBUG ERROR: {e}") # Isse terminal mein dekhein
            return render(request, 'success.html', {'status': False})