from django.urls import path

from applications.alcohol.api_views.alcohol_test import (
    AlcoholTestListView, AlcoholTestDetailView, AlcoholTestFilterView,
)


urlpatterns = [
    # Document
    path('alcohol-test/', AlcoholTestListView.as_view()),
    path('alcohol-test/<int:pk>/', AlcoholTestDetailView.as_view()),
    path('alcohol-test/filters/', AlcoholTestFilterView.as_view()),
]