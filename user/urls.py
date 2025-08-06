from django.urls import path
from.import views


urlpatterns=[
    path('',views.index),
    path('home/',views.index),
    path('food/',views.food),
    path('about/',views.about),
    path('register/',views.register),
    path('contact/',views.contact),
    path('faqs/',views.faqs),
    path('login/',views.login),
    path('logout/',views.logout),
    path('cart/',views.cart),
    path('history/',views.orderhistory),
    path('profile/',views.myprofile),
    path('showcart/',views.showcart),
    path('foodcart/',views.fooditems),
    path('order/',views.order),
    path('portfolio/',views.portfolio),
    path('booktable/',views.booktable),
]