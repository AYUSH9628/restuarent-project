from django.contrib import admin
from .models import *

class contactusAdmin(admin.ModelAdmin):
    list_display = ('Name','Email','Mobile','Subject','Message')


admin.site.register(contactus,contactusAdmin)

class tbl_registerAdmin(admin.ModelAdmin):
    list_display = ('name','email','mobile','pincode','address','city','password','picture')

admin.site.register(tbl_register,tbl_registerAdmin)


class tbl_categoryAdmin(admin.ModelAdmin):
    list_display = ('id','food_category','category_picture')

admin.site.register(tbl_category,tbl_categoryAdmin)


class tbl_sliderAdmin(admin.ModelAdmin):
    list_display = ('id','slider_picture','title','description')

admin.site.register(tbl_slider,tbl_sliderAdmin)


class tbl_productAdmin(admin.ModelAdmin):
    list_display = ('id','food_name','category','price','discount_price','quantity','food_image')


admin.site.register(tbl_product,tbl_productAdmin)


class tbl_cartAdmin(admin.ModelAdmin):
    list_display = ('id','userid','product_id','product_image','product_price','quantity','total_price','product_name','added_date')
admin.site.register(tbl_cart,tbl_cartAdmin)


class tbl_orderAdmin(admin.ModelAdmin):
    list_display = ('id','userid','product_image','product_name','product_quantity','total_price','status','order_date')

admin.site.register(tbl_order,tbl_orderAdmin)

class tbl_booktableAdmin(admin.ModelAdmin):
    List_display=('id','name','email','mobile','no_of_people','date_of_booking','time_of_booking','type_of_event')
admin.site.register(tbl_booktable,tbl_booktableAdmin)
