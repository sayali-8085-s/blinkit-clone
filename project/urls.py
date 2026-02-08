"""
URL configuration for project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from app import views
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path,include

# below mention imports are for image display through admin pannal


urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.home,name='home'),
    path('login/',views.login,name='login'),
    path('paan/',views.paan,name='paan'),
    path('fruits/',views.fruits,name='fruits'),
    path('cold/',views.cold,name='cold'),
    path('snacks/',views.snacks,name='snacks'),
    path('baby/',views.baby,name='baby'),
    path('petcare/',views.petcare,name='petcare'),
    path('pharma/',views.pharma,name='pharma'),
    path('aata/',views.aata,name='aata'),
    path('dairy/',views.dairy,name='dairy'),
    path('adminpage/',views.adminpage,name='adminpage'),
    path('alldata/',views.alldata,name='alldata'),
    path('firstfive/',views.firstfive,name='firstfive'),
    path('lastfive/',views.lastfive,name='lastfive'),
    path('edit/<int:pk>/',views.edit,name='edit'),
    path('delete/<int:pk>/',views.delete,name='delete'),
    path('aman/<int:jatin>/',views.aman,name='aman'),
    path('registration/',views.registration,name='registration'),
    path('register/',views.register,name='register'),
    path('users/<int:pk>/',views.users,name='users'),
    path('landing/<int:pk>/',views.landing,name='landing'),
    path('addlanding/',views.addlanding,name='addlanding'),
    path('search/',views.search,name='search'),
    
    path("add-to-cart/", views.add_to_cart, name="add_to_cart"),
    path("cart/", views.card_page, name="card_page"),
     path('remove/<int:pk>/', views.remove, name='remove'),
     path('searchp/', views.search_products, name='search_products'),
     path('logout/', views.logout, name='logout'),

      path("payment/", views.payment, name="payment"),
       path('payment-status', views.payment_status, name='payment-status')

# add product
    # path('addproduct/',views.addproduct,name='addproduct'),
    # cart
    # path('addtocart/<int:p_id>',views.addtocart, name="addtocart"),
    # path('cart/',views.cart,name='cart')


#    yeh add to card self se kiya tha 
    # path('product/',views.product,name='product'),
    # path('add/',views.add,name='add')
   
] +  static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
