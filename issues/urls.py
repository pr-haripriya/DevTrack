from django.urls import path
from .views import ReporterView, IssueView

urlpatterns = [
        path("api/reporters/", ReporterView.as_view()),
        path("api/issues/",IssueView.as_view())
    ]
