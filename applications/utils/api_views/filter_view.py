from applications.utils.resp_tools import Resp
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.pagination import PageNumberPagination
import traceback
from rest_framework.permissions import IsAuthenticated

class CustomFilterView(APIView, PageNumberPagination):
    permission_classes = (IsAuthenticated,)

    model = None
    request_serializer = None
    response_serializer = None

    def get_model(self):
        return self.model
    def get_response_serializer(self):
        return self.response_serializer
    def get_request_serializer(self):
        return self.request_serializer
    
    def post( self, request, format=None ):
        try:
            filter = request.data.get( "filter", {} )
            exclude = request.data.get( "exclude", {} )

            model_objects = self.model.objects.filter( **filter ).exclude( **exclude ).select_related().order_by('-created')
            
            results         = self.paginate_queryset( model_objects, request, view = self )
            previous_link   = self.get_previous_link()
            next_link       = self.get_next_link()
            count           = model_objects.count()

            is_paginated = bool( request.GET.get( 'page', None ) )

            if is_paginated:
                serializer_data = self.response_serializer( results, many = True )
            else:
                serializer_data = self.request_serializer( model_objects, many = True )

            return Resp(
                data_           = serializer_data.data,
                pagination_     = is_paginated, 
                previous_link_  = previous_link, 
                next_link_      = next_link,
                count_          = count,
            ).send()

        except:
            tb = traceback.format_exc()
            print( tb )
            return Resp(
                msg_    = tb, 
                status_ = False, 
                code_   = status.HTTP_400_BAD_REQUEST
            ).send()