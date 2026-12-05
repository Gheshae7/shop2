from django.shortcuts import render
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from .models import Product, ProductsImages, Category, ProductVariant, AttributeValue, Tag, SpecificationCategory, ProductSpecification, ProductDeliveryInfo, Comment, Banner, ProductView, CommentReaction, RecentSearch
from site_settings.models import Feature
from site_settings.models import QuestionAnswer
from django.db.models import Prefetch, Max, Min, Sum, Count, Avg, Subquery, OuterRef, Q, Exists
from django.utils.timezone import now, timedelta
import json
from django.http import JsonResponse
from order.models import OrderItem


class ProductListView(ListView):
    """This class is designed to display products to the user and includes filtering capabilities based
on category and other criteria.
"""
    
    template_name = 'product/products.html'
    model = Product
    context_object_name = 'products'
    
    def get_queryset(self):
        query = super().get_queryset()
        if self.request.user.is_authenticated:
            cart_items = OrderItem.objects.filter(
                order__user=self.request.user,
                order__is_active=True,
                order__status='placed',
                order__is_paid=False,
                product_variant__product_id=OuterRef('pk'),
                is_active=True,
            )
            query = query.filter(is_active=True,).prefetch_related(Prefetch('images', queryset=ProductsImages.objects.filter(is_active=True, is_main=True))).select_related('category').annotate(discount=Max('variants__discount'), price=Min('variants__price'), sales_count=(Sum('variants__sales_count')), rating=Avg('comments__rating'), stock=Sum('variants__stock'), count_view=Count('count_views', distinct=True), is_in_cart = Exists(cart_items))
            
        query = query.filter(is_active=True,).prefetch_related(Prefetch('images', queryset=ProductsImages.objects.filter(is_active=True, is_main=True))).select_related('category').annotate(discount=Max('variants__discount'), price=Min('variants__price'), sales_count=(Sum('variants__sales_count')), rating=Avg('comments__rating'), stock=Sum('variants__stock'), count_view=Count('count_views', distinct=True),)
        
        
        # order
        order_by_params = self.request.GET.get('order_by')
        
        # filter
        category_params = self.request.GET.get('category')
        min_price = self.request.GET.get('min-price')
        max_price = self.request.GET.get('max-price')
        discount_params = self.request.GET.get('discount')
        is_new_params = self.request.GET.get('is_new')
        stock_params = self.request.GET.get('stock')
        
        # search
        search_params = self.request.GET.get('search')
        
        
    # region filter by
        
        # fiter by category_params
        if category_params and category_params != 'همه':
            query = query.filter(category__name__exact=category_params) 
            
            
        # filter by min_price
        if min_price:
            query = query.filter(price__gte=min_price)
            
            
        # filter by max_price
        if max_price:
            query = query.filter(price__lte=max_price)


        # filter by discount_params
        if discount_params == 'true':
            query = query.filter(discount__isnull=False)
            
            
         # filter by stock_params
        if stock_params == 'true':
            query = query.filter(stock__gte=1)
                
        
        # filter by is_new_params
        if is_new_params == 'true':
            query = query.filter(created_at__gte=(now() - timedelta(days=7)))

            
    # endregion filter by
        
        
    # region order by
        
        # sort by popular_params
        if order_by_params == 'popular':
            query = query.order_by('-count_view', '-sales_count')
            
        
        # sort by price_asc_params
        if order_by_params == 'price_asc':
            query = query.order_by('price')
            
        
        # sort by price_desc_params
        if order_by_params == 'price_desc':
            query = query.order_by('-price')

        
        # sort by rating_params
        if order_by_params == 'rating':
            query = query.order_by('-rating')
            
            
        # sort by newest
        if order_by_params == 'newest':
            query = query.order_by('-created_at')
            
    # endregion sort by


    # region search by 
    
        if search_params:
            if self.request.user.is_authenticated:
                current_recent_search = RecentSearch.objects.filter(query=search_params, user=self.request.user).first()
                if current_recent_search is None:
                    RecentSearch.objects.create(query=search_params, user=self.request.user)
            query = query.filter(Q(brand__name__icontains=search_params) |
                Q(brand__url_name__icontains=search_params) |
                Q(category__name__icontains=search_params) |
                Q(category__url_name__icontains=search_params) |
                Q(category__parent__name__icontains=search_params) |
                Q(category__parent__url_name__icontains=search_params) |
                Q(tag__name__icontains=search_params) |
                Q(tag__name__icontains=search_params) |
                Q(name__icontains=search_params)
            )
    
    # endregion search by 
        
        return query
    
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['seven_days_ago'] = now() - timedelta(days=7)
        context['categories'] = Category.objects.filter(is_active=True).order_by('?')[:9]
        context['max_price'] = ProductVariant.objects.aggregate(Max('price'))['price__max']
        context['min_price'] = ProductVariant.objects.aggregate(Min('price'))['price__min']
        context['banner'] = Banner.objects.filter(is_active=True,).first()
        context['features'] = Feature.objects.filter(is_active=True, position__exact='products').order_by('?')[:4]
        context['count_product'] = self.get_queryset().count()
        context['show_sort_by'] = self.request.GET.get('order_by')
        return context
    
    
    def get_template_names(self):

        if self.request.headers.get('x-requested-with') == 'XMLHttpRequest':
            return ['product/includes/product_list.html']

        return [self.template_name]
    
    
def get_client_ip(request, product_id):
    ip_address = request.META.get('REMOTE_ADDR')
    product_view, created = ProductView.objects.get_or_create(ip=ip_address, product_id=product_id)
    if created:
        print('created new product_view')
    else:
        print('not created new product_view')   
     

class ProductDetailView(DetailView):
    """This class is intended to display the details of a product."""
    
    model = Product
    template_name = 'product/product_detail.html'
    context_object_name = 'product'
    
    def get_queryset(self, *args, **kwargs):
        query = super().get_queryset(*args, **kwargs)
        query = query.select_related('category', 'brand').prefetch_related(Prefetch('images', queryset=ProductsImages.objects.filter(is_active=True)), Prefetch('comments', queryset=Comment.objects.filter(is_active=True,).order_by('-created_at').annotate(like=Count('reactions', filter=Q(reactions__reaction='like')), dislike=Count('reactions', filter=Q(reactions__reaction='dislike'))))).annotate(stock=Sum('variants__stock', distinct=True), sales_count=Sum('variants__sales_count', distinct=True), discount=Max('variants__discount'), price=Min('variants__price'), comments_avg=Avg('comments__rating'), count_view=Count('count_views', distinct=True))
        return query
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['seven_days_ago'] = now() - timedelta(days=7)
        context['attributes'] = AttributeValue.objects.filter(variants__product=self.object, is_active=True).select_related('attribute').distinct()
        context['images_json'] = [
            {'url': img.image.url, 'is_main': img.is_main}
            for img in self.object.images.all()
        ] or [{'url': '/static/images/no-image.png', 'is_main': True}]
        context['tags'] = Tag.objects.filter(is_active=True, product=self.object)
        context['specifications_categories'] = SpecificationCategory.objects.filter(is_active=True, product_specification__product=self.object).prefetch_related(Prefetch('product_specification', queryset=ProductSpecification.objects.filter(is_active=True))).distinct()
        context['question_answer'] = QuestionAnswer.objects.filter(Q(position__exact='product_detail')|Q(product=self.object), is_active=True,)
        context['deliveries_info'] = ProductDeliveryInfo.objects.filter(is_active=True, product=self.object)
        context['comments_count'] = self.object.comments.aggregate(Count('id'))['id__count']
        first_image = ProductsImages.objects.filter(product=OuterRef('pk'), is_main=True, is_active=True).values_list('image',)[:1]
        context['popular_poducts'] = Product.objects.filter(is_active=True).select_related('category', 'brand').annotate(discount=Max('variants__discount'), sales_count=Sum('variants__sales_count', distinct=True), price=Min('variants__price')).order_by('-sales_count').prefetch_related(Prefetch('images', queryset=ProductsImages.objects.filter(is_active=True, is_main=True)))[:10]
        get_client_ip(self.request, self.object.id)

        return context
    
    
def get_price(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        attributes = AttributeValue.objects.filter(value__in=[data.get('color'), data.get('size')])
        product_varinat = ProductVariant.objects.filter(product_id=data.get('product_id'))
        for attr in attributes:
            product_varinat = product_varinat.filter(attributes=attr)
        
        product_varinat = product_varinat.first()
        if product_varinat.discount is None:
            return JsonResponse({
                'price': product_varinat.price,
                'price_discount': None,
                'saving': None,
            })
        else:
            dis = ((product_varinat.price / 100) * product_varinat.discount)
            return JsonResponse({
                'price': product_varinat.price,
                'price_discount': (product_varinat.price - dis),
                'saving': dis
            })


def add_comment_product(request):

    if request.method == 'POST':
        data = json.loads(request.body)
        if data is not None:
            if request.user.is_authenticated:
                Comment.objects.create(product_id=data.get('product_id'), title=data.get('title'), text=data.get('text'), rating=data.get('rating'), name=data.get('name'), author_id=request.user.id, is_active=False)
                return JsonResponse({
                    'icon': 'success',
                    'message': 'از نظر شما ممنونیم پس از بررسی نظر شما نمایش داده می شود.'
                })
            else:
                Comment.objects.create(product_id=data.get('product_id'), title=data.get('title'), text=data.get('text'), rating=data.get('rating'), name=data.get('name'), is_active=False)
                return JsonResponse({
                    'icon': 'success',
                    'message': 'از نظر شما ممنونیم پس از بررسی نظر شما نمایش داده می شود.'
                })
  
  
def like_dislike_comments(request):
    if request.method == 'POST':
        if request.user.is_authenticated:
            data = json.loads(request.body)
            current_like = CommentReaction.objects.filter(user=request.user, comment_id=data.get('comment_id')).first()
            if data.get('action') == 'like':
                if current_like:
                    if current_like.reaction == 'like':
                        current_like.delete()
                        return JsonResponse({
                            'action': 'minus',
                            'id': f"comment_likes_{ data.get('comment_id') }"
                        })
                    elif current_like.reaction == 'dislike':
                        current_like.reaction = 'like'
                        current_like.save()
                        return JsonResponse({
                            'action': 'plus_minus',
                            'id_0': f"comment_likes_{ data.get('comment_id') }",
                            'id_1': f"comment_dislikes_{ data.get('comment_id') }",
                        })
                else:
                    CommentReaction.objects.create(user=request.user, comment_id=data.get('comment_id'), reaction='like')
                    return JsonResponse({
                        'action': 'plus',
                        'id': f"comment_likes_{ data.get('comment_id') }"
                    })
            if data.get('action') == 'dislike':
                if current_like:
                    if current_like.reaction == 'dislike':
                        current_like.delete()
                        return JsonResponse({
                            'action': 'minus',
                            'id': f"comment_dislikes_{ data.get('comment_id') }"
                        })
                    elif current_like.reaction == 'like':
                        current_like.reaction = 'dislike'
                        current_like.save()
                        return JsonResponse({
                            'action': 'minus_plus',
                            'id_0': f"comment_likes_{ data.get('comment_id') }",
                            'id_1': f"comment_dislikes_{ data.get('comment_id') }",
                        })
                else:
                    CommentReaction.objects.create(user=request.user, comment_id=data.get('comment_id'), reaction='dislike')
                    return JsonResponse({
                        'action': 'plus',
                        'id': f"comment_dislikes_{ data.get('comment_id') }"
                    })
             
        else:
            return JsonResponse({
                'icon': 'error',
                'message': 'برای لایک و دیسلاک باید وارد حساب کاربری خود شده باشید'
            })   
  