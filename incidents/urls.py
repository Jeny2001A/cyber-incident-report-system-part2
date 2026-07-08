from django.urls import path
from . import views


urlpatterns = [

    path(
        '',
        views.home,
        name='home'
    ),

    path(
        'register/',
        views.register,
        name='register'
    ),

    path(
        'incident/<int:incident_id>/',
        views.incident_detail,
        name='incident_detail'
    ),

    path(
        'incident/<int:incident_id>/edit/',
        views.incident_edit,
        name='incident_edit'
    ),

    path(
        'incident/<int:incident_id>/delete/',
        views.incident_delete,
        name='incident_delete'
    ),

]