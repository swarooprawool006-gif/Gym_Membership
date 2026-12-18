from django.urls import path
from .views import (
    member_create,
    member_update,
    member_delete,
    MemberDetailView,
    MemberListView
)

urlpatterns = [
    path(
        'add/',
        member_create,
        name='member_create'
    ),
    path(
        '',
        MemberListView.as_view(),
        name='member_list'
    ),
    path(
        '<int:pk>/',
        MemberDetailView.as_view(),
        name='member_detail'
    ),
    path(
        '<int:pk>/edit/',
        member_update,
        name='member_update'
    ),
    path(
        '<int:pk>/delete/',
        member_delete,
        name='member_delete'
    ),
]