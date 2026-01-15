from django.urls import path

from applications.management.api_views.control import (
    ControlListView, ControlDetailView, ControlFilterView,
)

urlpatterns = [
    # Control
    path('control/', ControlListView.as_view()),
    path('control/<int:pk>/', ControlDetailView.as_view()),
    path('control/filters/', ControlFilterView.as_view()),
]