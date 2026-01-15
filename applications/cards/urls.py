from django.urls import path

from applications.cards.api_views.booklet import (
    BookletListView, BookletDetailView, BookletFilterView, BookletCategoryQuestionsAPIView,
)
from applications.cards.api_views.category import (
    CategoryListView, CategoryDetailView, CategoryFilterView,
)
from applications.cards.api_views.sub_category import (
    SubCategoryListView, SubCategoryDetailView, SubCategoryFilterView,
)
from applications.cards.api_views.question import (
    QuestionListView, QuestionDetailView, QuestionFilterView,
)
from applications.cards.api_views.answer import (
    AnswerListView, AnswerDetailView, AnswerFilterView,
)
from applications.cards.api_views.card import (
    CardListView, CardDetailView, CardFilterView,
)
from applications.cards.api_views.booklet_user import (
    BookletUserListView, BookletUserDetailView, BookletUserFilterView, BookletUserDanger, SupervisorInfoAPIView,
    BlooketUserAreaChartView,
    BlooketUserDangerChartView,
    BlooketUserAverageChartView,
    BlooketUserAverageWeekChartView,
    BlooketUserChartAll,
    ExportAllPowerBI,
    UserPowerBIView,
    BookletUserPowerBIView,
    SupervisorPowerBIView
)
from applications.cards.api_views.booklet_user_answer import (
    BookletUserAnswerListView, BookletUserAnswerDetailView, BookletUserAnswerFilterView,
)
from applications.cards.api_views.location import (
    LocationListView, LocationDetailView, LocationFilterView,
)
from applications.cards.api_views.alert import (
    AlertListView, AlertDetailView, AlertFilterView,
)

urlpatterns = [
    # Questions
    path('booklet/', BookletListView.as_view()),
    path('booklet/<int:pk>/', BookletDetailView.as_view()),
    path('booklet/filters/', BookletFilterView.as_view()),
    path('booklet/<int:booklet_id>/categories/', BookletCategoryQuestionsAPIView.as_view()),

    # Category
    path('category/', CategoryListView.as_view()),
    path('category/<int:pk>/', CategoryDetailView.as_view()),
    path('category/filters/', CategoryFilterView.as_view()),

    # SubCategory
    path('sub-category/', SubCategoryListView.as_view()),
    path('sub-category/<int:pk>/', SubCategoryDetailView.as_view()),
    path('sub-category/filters/', SubCategoryFilterView.as_view()),

    # Question
    path('question/', QuestionListView.as_view()),
    path('question/<int:pk>/', QuestionDetailView.as_view()),
    path('question/filters/', QuestionFilterView.as_view()),

    # Answer
    path('answer/', AnswerListView.as_view()),
    path('answer/<int:pk>/', AnswerDetailView.as_view()),
    path('answer/filters/', AnswerFilterView.as_view()),

    # Card
    path('card/', CardListView.as_view()),
    path('card/<int:pk>/', CardDetailView.as_view()),
    path('card/filters/', CardFilterView.as_view()),

    # BookletUser
    path('booklet-user/', BookletUserListView.as_view()),
    path('booklet-user/<int:pk>/', BookletUserDetailView.as_view()),
    path('booklet-user/filters/', BookletUserFilterView.as_view()),
    path('booklet-user/supervisor-score-bar/', SupervisorInfoAPIView.as_view()),

    path('booklet-user/danger/', BookletUserDanger.as_view()),
    path('booklet-user/chart-per-area/', BlooketUserAreaChartView.as_view()),
    path('booklet-user/chart-per-danger/', BlooketUserDangerChartView.as_view()),
    path('booklet-user/average/', BlooketUserAverageChartView.as_view()),
    path('booklet-user/average-week/', BlooketUserAverageWeekChartView.as_view()),

    # BookletUser Power BI
    path('booklet-user/chart-all/', BlooketUserChartAll.as_view()),
    path('booklet-user/power-bi/', ExportAllPowerBI.as_view()),
    path('booklet-user/power-bi/user/', UserPowerBIView.as_view()),
    path('booklet-user/power-bi/booklet-user/', BookletUserPowerBIView.as_view()),
    path('booklet-user/power-bi/supervisor/', SupervisorPowerBIView.as_view()),


    # BookletUserAnswer
    path('booklet-user-answer/', BookletUserAnswerListView.as_view()),
    path('booklet-user-answer/<int:pk>/', BookletUserAnswerDetailView.as_view()),
    path('booklet-user-answer/filters/', BookletUserAnswerFilterView.as_view()),

    # Location
    path('location/', LocationListView.as_view()),
    path('location/<int:pk>/', LocationDetailView.as_view()),
    path('location/filters/', LocationFilterView.as_view()),

    # Alert
    path('alert/', AlertListView.as_view()),
    path('alert/<int:pk>/', AlertDetailView.as_view()),
    path('alert/filters/', AlertFilterView.as_view()),
]