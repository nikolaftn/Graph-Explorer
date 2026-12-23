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
        path("workspace/<str:workspace_id>/search/", views.search_graph, name="search_graph"),
        path("workspace/<str:workspace_id>/filter/",views.filter_graph,name="filter_graph"),
        path("workspace/<str:workspace_id>/reset/",views.reset_graph,name="reset_graph")
]
