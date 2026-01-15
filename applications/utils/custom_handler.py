import traceback
from rest_framework.views import exception_handler
from applications.utils.resp_tools import Resp
from rest_framework import status
from django.core.exceptions import ObjectDoesNotExist, PermissionDenied, ValidationError
from django.http import HttpResponseBadRequest, Http404


def custom_exception_handler(exc, context):
    view = context['view']
    if hasattr(view, 'queryset') and view.queryset is not None and view.queryset != [] and hasattr(view, 'serializer_class'):
        model = view.queryset.model
        if isinstance(exc, ObjectDoesNotExist):
            return Resp(msg_="No se encontro " + str(model.__name__), status_=False, code_=status.HTTP_500_INTERNAL_SERVER_ERROR).send()
        
        if isinstance(exc, Http404):
            return Resp(msg_="No se encontro resultados de: " + str(model.__name__), status_=False, code_=status.HTTP_404_NOT_FOUND).send()
        
    if isinstance(exc, ObjectDoesNotExist):
        return Resp(msg_="No se encontro el modelo", status_=False, code_=status.HTTP_500_INTERNAL_SERVER_ERROR).send()
        
    if isinstance(exc, Http404):
        return Resp(msg_="No se encontro resultados del modelo ", status_=False, code_=status.HTTP_404_NOT_FOUND).send()
    
    if isinstance(exc, PermissionDenied):
        return Resp(msg_="No tienes permiso para realizar esta acción", status_=False, code_=status.HTTP_403_FORBIDDEN).send()
        
    if isinstance(exc, ValidationError):
        return Resp(msg_="Se ha producido un error de validación.", status_=False, code_=status.HTTP_502_BAD_GATEWAY).send
    
    if isinstance(exc, HttpResponseBadRequest):
        return Resp(msg_="Solicitud no fue recibida correctamente.", status_=False, code_=status.HTTP_400_BAD_REQUEST).send()
    
    if isinstance(exc, AttributeError):
        return Resp(msg_="Se ha producido un error interno en el servidor.", data_=str(exc.args[0]), status_=False, code_=status.HTTP_400_BAD_REQUEST).send()

    response = exception_handler(exc, context)
    if response is not None:
        return response
    
    tb = traceback.format_exc()
    return Resp(msg_=tb, status_=False, code_=status.HTTP_500_INTERNAL_SERVER_ERROR).send()
