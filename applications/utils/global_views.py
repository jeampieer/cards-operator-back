
from rest_framework import status
from rest_framework.generics import (
    ListCreateAPIView,
    ListAPIView,
    CreateAPIView,
    RetrieveAPIView,
    DestroyAPIView,
    UpdateAPIView,
    RetrieveUpdateDestroyAPIView,
)
from .resp_tools import Resp
from .custom_serializer import AppSerializerPaginate

class PaginatedListView(ListAPIView):
    pagination_class = AppSerializerPaginate
    
    def list(self, request, *args, **kwargs):
        pagination = request.GET.get('page')
        if pagination is None:
                serializer = self.get_serializer(self.get_queryset(), many=True)
                return Resp(
                    data_=serializer.data,
                ).send()
                
        return super().list(request)

class PaginatedFilterView(ListAPIView):
    pagination_class = AppSerializerPaginate
    
    def list(self, request, *args, **kwargs):
        print("**************************************")
        print("Filterset params:", self.request.query_params.get('uuid__exact'))
        print("Search params:", self.request.query_params.get('search'))
        pagination = request.GET.get('page')
        queryset = self.filter_queryset(self.get_queryset())
        page = self.paginate_queryset(queryset)
        
        serializer = self.get_serializer(page, many=True)
        if pagination is None:
                serializer = self.get_serializer(queryset, many=True)
                return Resp(
                    data_=serializer.data,
                ).send()
        return self.get_paginated_response(serializer.data)

class PaginatedListCreateView(ListCreateAPIView):
    pagination_class = AppSerializerPaginate
    serializer_response_class = None
    def list(self, request, *args, **kwargs):
        if self.serializer_response_class is not None:
            self.serializer_class = self.serializer_response_class
        
        pagination = request.GET.get('page')
        if pagination is None:
                serializer = self.get_serializer(self.get_queryset(), many=True)
                return Resp(
                    data_=serializer.data,
                ).send()
                
        return super().list(request)
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Resp(data_=serializer.data, code_=status.HTTP_201_CREATED).send()
        return Resp(data_=serializer.errors, code_=status.HTTP_400_BAD_REQUEST, status_=False).send()

class AppCreateView(CreateAPIView):
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Resp(data_=serializer.data, code_=status.HTTP_201_CREATED).send()
        return Resp(data_=serializer.errors, code_=status.HTTP_400_BAD_REQUEST, status_=False).send()

class AppDestroyView(DestroyAPIView):
    model = object
    def destroy(self, request,*args, pk):
        instance = self.get_object()
        instance.state = False
        instance.save()
        return Resp(msg_= str(self.model.__name__) + " eliminado correctamente").send()
        
class AppUpdateView(UpdateAPIView):
    model = object
    def update(self, request, *args, **kwargs):
        
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Resp(data_=serializer.data, msg_= str(self.model.__name__) +  " actualizada correctamente").send()
        
        return Resp(data_=serializer.errors, msg_="Error actualizar " + str(self.model.__name__), status_=False, code_=status.HTTP_400_BAD_REQUEST).send()

class AppRetrieveView(RetrieveAPIView):
    model = object
    def retrieve(self, request, *args, pk):
        return Resp(msg_= str(self.model.__name__) +  " Encontrada", data_=self.get_serializer(self.get_object()).data).send()
        
class AppRetrieveUpdateDestroyView(RetrieveUpdateDestroyAPIView):
    model = object
    def retrieve(self, request, *args, pk):
        return Resp(msg_= str(self.model.__name__) +  " Encontrada", data_=self.get_serializer(self.get_object()).data).send()

    def update(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Resp(data_=serializer.data, msg_= str(self.model.__name__) + "actualizada correctamente").send()
        
        return Resp(data_=serializer.errors, msg_="Error actualizar  " + str(self.model.__name__), status_=False, code_=status.HTTP_400_BAD_REQUEST).send()
        
    def destroy(self, request,*args, pk):
        
        instance = self.get_object()
        instance.state = False
        instance.save()
        return Resp(msg_= str(self.model.__name__) + " eliminado correctamente").send()