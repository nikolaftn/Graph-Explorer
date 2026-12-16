from django.http import HttpResponse
from graph_explorer_platform.plugin_manager import PluginManager
from graph_explorer_platform.graph_service import GraphService
from django.shortcuts import render



def home(request):
    plugin_manager=PluginManager()
    plugin_manager.discover_plugins()

    source=plugin_manager.get_data_source("demo")
    visualizer=plugin_manager.get_visualizer("demo")

    service=GraphService(source,visualizer)

    graph_html=service.load(params={})
    
    context={
        "graph_html":graph_html,
        "source_name":source.name,
        "visualizer_name":visualizer.name
    }



    return render(request,"explorer/home.html",context)

