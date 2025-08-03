from django.core.serializers import serialize
from django.shortcuts import render
from .models import Category,Mahsulot
from .serializers import CategorySerializer,MahsulotSerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status,mixins,filters
from django.db.models import Q
from rest_framework.generics import GenericAPIView
from django_filters.rest_framework import DjangoFilterBackend
# Create your views here.



# class ListCreateMixins(mixins.ListModelMixin,mixins.CreateModelMixin,GenericAPIView):
#     queryset  = Mahsulot.objects.all()
#     serializer_class = MahsulotSerializer
#     filter_backends = [DjangoFilterBackend, filters.SearchFilter,filters.OrderingFilter]
#     filterset_fields = ['category','price']
#     search_fields = ['nomi']
#     ordering_fields = ['price','nomi']
#     ordering = ['price']
#
#
#     def get(self,request):
#         return self.list(request)
#
#     def post(self,request):
#         return self.create(request)
#
# class DetailUpdateDeleteMixins(mixins.RetrieveModelMixin,mixins.UpdateModelMixin,mixins.DestroyModelMixin,GenericAPIView):
#     queryset = Mahsulot.objects.all()
#     serializer_class = MahsulotSerializer
#
#     def get(self,request,pk):
#         return self.retrieve(request,pk = pk)
#
#     def put(self,request,pk):
#         return self.update(request,pk = pk)
#
#     def patch(self,request,pk):
#         return self.partial_update(request,pk = pk)
#
#     def delete(self,request,pk):
#         return self.destroy(request,pk = pk)


#<----------------------------------------------------------------->

# class ListCreateGenApiView(GenericAPIView):
#     queryset = Mahsulot.objects.all()
#     serializer_class = MahsulotSerializer
#
#     def get(self,request):
#         mahsulotlar = self.get_queryset()
#         category = request.GET.get('category')
#         price = request.GET.get('price')
#         search = request.GET.get('search')
#         ordering = request.GET.get('ordering')
#
#         if category:
#             mahsulotlar = mahsulotlar.filter(category=category)
#
#         if price:
#             mahsulotlar = mahsulotlar.filter(price = price)
#
#         if search:
#             mahsulotlar = mahsulotlar.filter(Q(nomi__icontains = search) | Q(price__icontains = search))
#
#         if ordering:
#             mahsulotlar = mahsulotlar.order_by(ordering)
#
#         serializers = self.get_serializer(mahsulotlar,many = True)
#         return Response(serializers.data,status=status.HTTP_201_CREATED)
#
#     def post(self,request):
#         serializers = self.get_serializer(data=request.data)
#         if serializers.is_valid():
#             serializers.save()
#             return Response(serializers.data,status=status.HTTP_200_OK)
#         return Response(serializers.errors,status=status.HTTP_400_BAD_REQUEST)
#
# class DetailUpdateDeleteGenApiView(GenericAPIView):
#     queryset = Mahsulot.objects.all()
#     serializer_class = MahsulotSerializer
#
#     def get_object(self,pk):
#         mahsulot = Mahsulot.objects.get(pk=pk)
#         return mahsulot
#
#     def get(self,request,pk):
#         mahsulot = self.get_object(pk=pk)
#         serializer = MahsulotSerializer(mahsulot)
#         return Response({'data':serializer.data,'status':status.HTTP_200_OK})
#
#     def put(self,request,pk):
#         mahsulot = self.get_object(pk=pk)
#         serializer = MahsulotSerializer(mahsulot,data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response({'data':serializer.data,'status':status.HTTP_200_OK})
#         return Response({'error':serializer.errors,'status':status.HTTP_400_BAD_REQUEST})
#
#     def patch(self,request,pk):
#         mahsulot = self.get_object(pk=pk)
#         serializer = MahsulotSerializer(mahsulot,data=request.data,partial=True)
#         if serializer.is_valid():
#             serializer.save()
#             return Response({'data':serializer.data,'status':status.HTTP_200_OK})
#         return Response({'error':serializer.errors,'status':status.HTTP_400_BAD_REQUEST})
#
#     def delete(self,request,pk):
#         mahsulot = self.get_object(pk=pk)
#         mahsulot.delete()
#         return Response({'status':status.HTTP_200_OK})

#<------------------------------------------------------------------------------------------------->

@api_view(["GET"])
def mah_list(request):
    mahsulotlar = Mahsulot.objects.all()
    category = request.GET.get('category')
    price = request.GET.get('price')
    if category:
        mahsulotlar = mahsulotlar.filter(category = category)

    if price:
        mahsulotlar = mahsulotlar.filter(price = price)

    price_gt = request.GET.get('price_gt')
    if price_gt:
        mahsulotlar = mahsulotlar.filter(price__gt=price_gt)

    price_lt = request.GET.get('price_lt')
    if price_lt:
        mahsulotlar = mahsulotlar.filter(price__lt=price_lt)

    search = request.GET.get('search')

    if search:
        mahsulotlar = mahsulotlar.filter(Q(nomi__icontains = search) | Q(price__icontains = search))
    ordering = request.GET.get('ordering')

    if ordering:
        mahsulotlar = mahsulotlar.order_by(ordering)

    serializers = MahsulotSerializer(mahsulotlar,many=True)
    return Response({'data':serializers.data,'count':len(mahsulotlar),'status':status.HTTP_200_OK})

@api_view(["POST"])
def mah_create(request):
    serializer = MahsulotSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({'data':serializer.data,'status':status.HTTP_400_BAD_REQUEST})
    return Response({'status':status.HTTP_400_BAD_REQUEST})

@api_view(["GET"])
def mah_detail(request,pk):
    mahsulotlar = Mahsulot.objects.get(id=pk)
    serializers = MahsulotSerializer(mahsulotlar)
    return Response({'data':serializers.data,'status':status.HTTP_200_OK})

@api_view(["PATCH"])
def mah_update(request,pk):
    mahsulot = Mahsulot.objects.get(id=pk)
    serializer = MahsulotSerializer(mahsulot,data=request.data,partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response({'data':serializer.data,'status':status.HTTP_200_OK})
    return Response({'status':status.HTTP_400_BAD_REQUEST})

@api_view(["DELETE"])
def mah_delete(request,pk):
    mahsulot = Mahsulot.objects.get(id=pk)
    mahsulot.delete()
    return Response(status=status.HTTP_200_OK)


