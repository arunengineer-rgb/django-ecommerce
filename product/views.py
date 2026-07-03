from django.http import HttpResponse
from django.shortcuts import render,redirect
from django.views import View
from .models import AddProduct
from django.contrib import messages
from user.views import login_required_for_seller
from user.models import CreateAccount
from .models import AddProduct,Shop
from buyer.models import Ordered


#DashBoard
class DashBoardView(View):
    
    @login_required_for_seller
    def get(self,request):
        t=0
        reven=0
        placed=[]
        shipped=[]
        cancelled=[]
        delivered=[]
        total=AddProduct.objects.filter(seller_id=request.session['user_id']).all()
        for i in total:
            total_orders=Ordered.objects.filter(product_name=i.product_name).first()
            if total_orders:
                if total_orders.status=='Placed':
                    placed.append(total_orders)
                elif total_orders.status=='Shipped':
                    shipped.append(total_orders)
                elif total_orders.status=='Delivered':
                    delivered.append(total_orders)
                else:
                    cancelled.append(total_orders)
                t=t+int(total_orders.qty)
                reven=reven+int(total_orders.price)
        seller_name=CreateAccount.objects.filter(id=request.session['user_id']).first()
        logo=Shop.objects.filter(shop_owner=request.session['user_id']).first()
        return render(request,'main_dashboard/main_dashboard.html',{"seller_name":seller_name,'logo':logo,"total_products":total.count(),"total_orders":t,"revenue":reven,"placed":placed,"shipped":shipped,"delivered":delivered,"cancelled":cancelled})
    

#Productlist
class AddProductView(View):
     @login_required_for_seller
     def get(self,request):
        if request.GET.get('search'):
            all_save_product=AddProduct.objects.filter(product_name__startswith=request.GET.get('search'),seller_id=request.session['user_id']).all()
        else:
            all_save_product=AddProduct.objects.filter(seller_id=request.session['user_id']).all()
        seller_name=CreateAccount.objects.filter(id=request.session['user_id']).first()
        logo=Shop.objects.filter(shop_owner=request.session['user_id']).first()
        return render(request,'add_product/add_product.html',{"all_save_product":all_save_product,"seller_name":seller_name,'logo':logo})
     
     @login_required_for_seller
     def post(self,request):
        edit_product=AddProduct.objects.filter(id=int(request.POST['update_product_identifier'])).first()
        edit_product.product_name=request.POST['product_name']
        edit_product.description=request.POST['description']
        edit_product.price=request.POST['price']
        edit_product.item_stock=request.POST['item_stock']
        edit_product.category=request.POST['category']
        edit_product.upload_image=request.FILES.get('upload_image')
        edit_product.seller_id_id=int(request.session['user_id'])
        edit_product.save()
        return redirect('seller:add_product_link')


#New Product Add
class ProductInfoView(View):
     @login_required_for_seller
     def get(self,request):
        seller_name=CreateAccount.objects.filter(id=request.session['user_id']).first()
        logo=Shop.objects.filter(shop_owner=request.session['user_id']).first()
        return render(request,'product_info/product_info.html',{"seller_name":seller_name,'logo':logo})
     
     @login_required_for_seller
     def post(self,request):
         product_store=AddProduct(product_name=request.POST['product_name'],description=request.POST['description'],price=request.POST['price'],item_stock=request.POST['item_stock'],category=request.POST['category'],upload_image=request.FILES['upload_image'],seller_id=CreateAccount.objects.filter(id=request.session['user_id']).first())
         product_store.save()
         messages.error(request,"Product Save!")
         return redirect('seller:product_info_link')
     

#Update Product Add
class ProductUpdateView(View):

    @login_required_for_seller
    def get(self,request,id):
        edit_product=AddProduct.objects.filter(id=id).first()
        seller_name=CreateAccount.objects.filter(id=request.session['user_id']).first()
        logo=Shop.objects.filter(shop_owner=request.session['user_id']).first()
        return render(request,'product_info/product_info.html',{"edit_product":edit_product,"seller_name":seller_name,'logo':logo})
    
#Delete Product
class Delete(View):

    @login_required_for_seller
    def get(self,request,id):
        edit_product=AddProduct.objects.filter(id=id).first()
        edit_product.delete()
        return redirect('seller:add_product_link')
    


class ProfileSettingsView(View):

    @login_required_for_seller
    def get(self,request):
        seller_name=CreateAccount.objects.filter(id=request.session['user_id']).first()
        logo=Shop.objects.filter(shop_owner=request.session['user_id']).first()
        #print(logo.shop_logo)
        #print("LOGO PATH:", logo.shop_logo)
        #print("LOGO URL:", logo.shop_logo.url)
        #print("LOGO FULL PATH:", logo.shop_logo.path)  # ← add this
        return render(request,'profile_settings/profile_settings.html',{"seller_name":seller_name,'logo':logo})
    
    @login_required_for_seller
    def post(self,request):

        shop_name=CreateAccount.objects.filter(id=request.session['user_id']).first()
        if request.FILES.get('shop_logo'):
            shop_details=Shop.objects.filter(shop_owner_id=request.session['user_id']).first()
            shop_details.shop_logo=request.FILES['shop_logo']
            shop_details.save()
            
        if request.POST.get('store_name'):
            shop_name.store_name=request.POST['store_name']
            shop_name.save()
        
        return redirect('seller:settings_link')

class RemoveLogo(View):
    @login_required_for_seller
    def get(self,request,remove_id):
        if remove_id==request.session['user_id']:
            logo=Shop.objects.filter(shop_owner=request.session['user_id']).first()
            logo.shop_logo='default_logo/default_logo.jfif'
            logo.save()
        return redirect('seller:settings_link')

#Orders
class OrderView(View):
    @login_required_for_seller
    def get(self,request):
        orders=[]
        seller_name=CreateAccount.objects.filter(id=request.session['user_id']).first()
        logo=Shop.objects.filter(shop_owner=request.session['user_id']).first()
        product_name=AddProduct.objects.filter(seller_id=request.session['user_id']).all()
        for i in product_name:
            order_status=Ordered.objects.filter(product_name=i.product_name).first()
            if order_status:
                if order_status.product_name==i.product_name:
                    orders.append(order_status)
        return render(request,'orders/order.html',{"seller_name":seller_name,'logo':logo,'orders':orders})
    
    @login_required_for_seller
    def post(self,request,id):
        if request.POST.get('status'):
            Ordered.objects.filter(id=id).update(status=request.POST.get('status'))
            return redirect('seller:orders_link')


#Logout
class LogoutView(View):
    @login_required_for_seller
    def get(self,request):
        request.session.flush()
        return redirect('account:login_link')