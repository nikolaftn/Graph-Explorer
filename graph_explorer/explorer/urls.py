from django.urls import path
from . import views

app_name = "explorer"
urlpatterns = [
    path('',views.home, name='home'),
    path("workspace/<str:workspace_id>/switch/",
         views.switch_workspace,
         name="switch_workspace"),
        path("workspace/<str:workspace_id>/close/",
             views.close_workspace,
             name="close_workspace"),
]
