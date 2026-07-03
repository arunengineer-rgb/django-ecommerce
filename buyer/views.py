from django.shortcuts import render,redirect
from django.http import HttpResponse,JsonResponse
from django.views import View
from .utils import startswith_upper
from product.models import AddProduct
from user.views import login_required_for_customer
import json
from buyer.models import CartItem,Ordered
from user.models import CreateAccount
from boss.models import Banner
from django.contrib import messages
from django.core.cache import cache
import random

class HomePageView(View):
    @login_required_for_customer
    def get(self,request):
        empty_list=[]
        user=CreateAccount.objects.filter(id=request.session['user_id']).first()
        search_query=request.GET.get('search','').strip()
        if search_query:
            search_results=AddProduct.objects.filter(product_name__istartswith=search_query)
            if len(search_results)==0:
                search_results=AddProduct.objects.filter(description__icontains=search_query)
            return render(request,'home/home.html',{
                "offer_banner":None,
                "user":user,
                "random_five":[],
                "new":search_results,
                "search_query":search_query,
            })
        categories=cache.get('home_page_categories')
        if categories is None:
            all_categories = [
                ("fashion","Fashion"),
                ("electronics","Electronics"),
                ("home-living","Home"),
                ("sports-fitness","Sports"),
                ("beauty","Beauty"),
                ("books-stationary","Books"),
                ("toys","Toys"),
            ]
            categories=random.sample(all_categories,5)
        cache.set("home_categories", categories, timeout=60*60)
        for i in categories:
            filter_product=AddProduct.objects.filter(category=i[1]).all()
            if filter_product:
                one_random_product=random.choice(list(filter_product))
                empty_list.append((i[0],one_random_product))
        offer_banner=Banner.objects.filter(active=True).first()
        last=AddProduct.objects.order_by("-id")[:5]
        return render(request,'home/home.html',{"offer_banner":offer_banner,"user":user,"random_five":empty_list,"new":last})


class CategoryPageView(View):
    @login_required_for_customer
    def get(self,request,categories):
        categories=startswith_upper(categories)
        products=AddProduct.objects.filter(category__icontains=categories.split('&')[0].strip()).all()
        if request.GET:
            products=AddProduct.objects.filter(category__iexact=categories.split('&')[0].strip(),product_name__istartswith=request.GET['search']).all()
            if len(products)==0:
                products=AddProduct.objects.filter(category__iexact=categories,description__icontains=request.GET.get('search')).all()
        return render(request,'category/category.html',{'categories':categories,'products':products})

class ProductDetailView(View):
    @login_required_for_customer
    def get(self,request,categories,id):
        product=AddProduct.objects.filter(id=id).first()
        cart_count=CartItem.objects.filter(product_id=id).first()
        return render(request,'product_detail/product_detail.html',{'product':product,'categories':categories,'cart_count':cart_count})

    @login_required_for_customer
    def post(self,request,categories,id):
        qty=json.loads(request.body)
        customer_id=CreateAccount.objects.filter(id=request.session['user_id']).first()
        product=AddProduct.objects.filter(id=id).first()
        already=CartItem.objects.filter(customer_id=customer_id,product=product).first()
        if already:
            if qty['count']!=0:
                already.qty=int(qty['count'])
                already.save()
            else:
                already.delete()
        else:
            store=CartItem(customer_id=customer_id,product=product,qty=int(qty['count']))
            store.save()           

        return JsonResponse({'message':"success",'qty':qty})





class OrderPageView(View):
    @login_required_for_customer
    def get(self,request):
        comb=[]
        cart_item=Ordered.objects.filter(customer_id=request.session['user_id']).all()
        for i in cart_item:
            image=AddProduct.objects.filter(product_name=i.product_name).first()
            l=(i,image.upload_image)
            comb.append(l)
        return render(request,'my_orders/my_orders.html',{'myorder':comb})


class CheckOutView(View):
    @login_required_for_customer
    def post(self,request):
        cart_item=CartItem.objects.filter(customer_id=request.session['user_id']).all()
        user=CreateAccount.objects.filter(id=request.session['user_id']).first()
        if cart_item:
            for cart_item in cart_item:
                ordered=Ordered(customer_id=user,price=cart_item.product.price,order_id="#"+str(cart_item.id),qty=cart_item.qty,product_name=cart_item.product.product_name)
                ordered.save()
                cart_item.delete()
            messages.success(request,"Order placed successfully!")
        return redirect('cart_link')



class CartPageView(View):
    @login_required_for_customer
    def get(self,request):
        total=0
        cart_product=CartItem.objects.filter(customer_id=request.session['user_id']).all()
        for i in cart_product:
            total=total+(int(i.qty)*int(i.product.price))
        return render(request,'cart/cart.html',{'cart_product':cart_product,'total':total})

class CartDataView(View):
    @login_required_for_customer
    def get(self,request):
        total=0
        cart_product=CartItem.objects.filter(customer_id=request.session['user_id']).all()
        for i in cart_product:
            total=total+(int(i.qty)*int(i.product.price))
        return JsonResponse({'total':total})

class DeleteCartView(View):
    @login_required_for_customer
    def get(self,request,id):
        customer_id=CreateAccount.objects.filter(id=request.session['user_id']).first()
        product=AddProduct.objects.filter(id=id).first()
        already=CartItem.objects.filter(customer_id=customer_id,product=product).first()
        if already:
            already.delete()
        else:
            return HttpResponse('404 error')
        return redirect('cart_link')
    
class LogoutView(View):
    def get(self,request):
        request.session.flush()
        return redirect('account:login_link')