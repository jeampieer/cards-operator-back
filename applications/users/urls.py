from django.urls import path

from applications.users.api_views.user import (
    UserListView,
    UserDetailView,
    UserFilterView,
)

from applications.users.api_views.area import (
    AreaListView, AreaDetailView, AreaFilterView
)

from applications.users.api_views.guard import (
    GuardListView, GuardDetailView, GuardFilterView, GuardPowerBIView
)

from applications.users.api_views.company import (
    CompanyListView, CompanyDetailView, CompanyFilterView
)

from applications.users.api_views.sponsor import (
    SponsorListView, SponsorDetailView, SponsorFilterView
)

from applications.users.api_views.operator_supervisor import (
    OperatorSupervisorListView, OperatorSupervisorDetailView, OperatorSupervisorFilterView
)

app_name = 'user_app'
urlpatterns = [
    # Users
    path('user/', UserListView.as_view()),
    path('user/<int:pk>/', UserDetailView.as_view()),
    path('user/filters/', UserFilterView.as_view()),

    # Areas
    path('area/', AreaListView.as_view()),
    path('area/<int:pk>/', AreaDetailView.as_view()),
    path('area/filters/', AreaFilterView.as_view()),

    # Guardias
    path('guard/', GuardListView.as_view()),
    path('guard/<int:pk>/', GuardDetailView.as_view()),
    path('guard/filters/', GuardFilterView.as_view()),

    path('guard/power-bi/', GuardPowerBIView.as_view()),

    # Companies
    path('company/', CompanyListView.as_view()),
    path('company/<int:pk>/', CompanyDetailView.as_view()),
    path('company/filters/', CompanyFilterView.as_view()),

    # Sponsors
    path('sponsor/', SponsorListView.as_view()),
    path('sponsor/<int:pk>/', SponsorDetailView.as_view()),
    path('sponsor/filters/', SponsorFilterView.as_view()),

    # OperatorSupervisors
    path('operator-supervisor/', OperatorSupervisorListView.as_view()),
    path('operator-supervisor/<int:pk>/', OperatorSupervisorDetailView.as_view()),
    path('operator-supervisor/filters/', OperatorSupervisorFilterView.as_view()),

]