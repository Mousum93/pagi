from django.shortcuts import render
from myapp.models import *
from myapp.serializer import * 
from rest_framework.response import Response 
from rest_framework.decorators import api_view,permission_classes
from rest_framework.permissions import IsAuthenticated
from django.db.models import *
from rest_framework.pagination import PageNumberPagination
# Create your views here.

@api_view(['GET'])
def Search(request):
    search=request.GET.get('search')
    data= Person.objects.filter(
        Q(name__icontains=search)|
        Q(email__icontains=search)
    )
    per=PersonSerializer(data,many=True)
    return Response({"data":per.data})

@api_view(['POST'])
def Post(request):
    ser=PersonSerializer(data=request.data)
    if ser.is_valid():
        ser.save()
        return Response({"data":ser.save})
    else:
        return Response({"error":ser.errors})

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def Get(request):
    se=Person.objects.all()
    ser=PersonSerializer(se,many=True)
    return Response({"data":ser.data})

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def Show(request,id):
    se= Person.objects.get(id=id)
    ser=PersonSerializer(se)
    return Response({"data":ser.data})

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def Get(request):
    data = Person.objects.all()

    paginator = MyPagination()
    result = paginator.paginate_queryset(data, request)

    ser = PersonSerializer(result, many=True)
    return paginator.get_paginated_response(ser.data)