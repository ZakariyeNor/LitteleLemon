from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework import generics
from .models import MenuItem, Category
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .serializers import MenuItemSerializer, CategorySerializer

from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import permission_classes, throttle_classes

from rest_framework.throttling import AnonRateThrottle, UserRateThrottle

from .throttles import TenCallsPerMinute

from rest_framework.permissions import IsAdminUser
from django.contrib.auth.models import User, Group


class CategoriesView(generics.ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

class MenuItemsView(generics.ListCreateAPIView):
    queryset = MenuItem.objects.all()
    serializer_class = MenuItemSerializer
    ordering_fields = ['price', 'inventory']
    filterset_fields = ['price', 'inventory']
    search_fields = ['title']

@api_view()
@permission_classes([IsAuthenticated])
def Secure(request):
    return Response({"Message": "Some Secret message"})


@api_view()
@permission_classes([IsAuthenticated])
def manager_view(request):
    if request.user.groups.filter(name='Manager').exists():
        return Response({"Message": "Only Manager should see this"})
    else:
        return Response({"Message": "You are not authorized"}, 403)
   
@api_view(['POST','DELETE'])
@permission_classes([IsAdminUser])
def managers_saite(request):
    username = request.data['username']
    if username:
        user = get_object_or_404(User, username=username)
        managers = Group.objects.get(name='Manager')
        if request.method == 'POST':
            managers.user_set.add(user)
        elif request.method == 'DELETE':
            managers.user_set.remove(user)
        return Response({"Message": "Ok"})
    return Response({"Messsage": "error"}, status.HTTP_400_BAD_REQUEST)

@api_view()
@throttle_classes([AnonRateThrottle])
def throttle_check(request):
        return Response({"Message": "Successful"})

@api_view()
@throttle_classes([TenCallsPerMinute])
def throttle_check_auth(request):
        return Response({"Message": "Successful logged in"})
        




















""" from django.shortcuts import get_object_or_404
from rest_framework.response import Response
from rest_framework.decorators import api_view, renderer_classes
from .models import MenuItem, Category
from rest_framework import status
from decimal import Decimal
from django.core.paginator import Paginator, EmptyPage

# Create your views here.

@api_view(['GET','POST'])
def menu_items(request):
    if(request.method=='GET'):
        items = MenuItem.objects.select_related('category').all()
        
        # Filtering Category and price
        category_name = request.query_params.get('category')
        to_price = request.query_params.get('to_price')
        if category_name:
            items = items.filter(category__title=category_name)
        if to_price:
            items = items.filter(price__lte=to_price)
        
        # Searching & Ordering
        search = request.query_params.get('search')
        ordering = request.query_params.get('ordering')
        if search:
            items = items.filter(title__icontains=search)
        if ordering:
            ordering_fields = ordering.split(",")
            items = items.order_by(*ordering_fields)

        # Pagination
        perpage = request.query_params.get('perpage',default=2)
        page = request.query_params.get('page',default=1)
        paginator = Paginator(items, per_page=perpage)
        try:
            items = paginator.page(number=page)
        except EmptyPage:
            items = []


        serialized_item = MenuItemSerializer(items, many=True)
        return Response(serialized_item.data)
    elif request.method=='POST':
        serialized_item = MenuItemSerializer(data=request.data)
        serialized_item.is_valid(raise_exception=True)
        serialized_item.save()
        return Response(serialized_item.validated_data,status.HTTP_201_CREATED)


@api_view()
def single_item(request, id):
    
    item = get_object_or_404(MenuItem,pk=id)
    serialized_item = MenuItemSerializer(item)
    return Response(serialized_item.data) """
