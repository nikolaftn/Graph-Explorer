from django.apps import apps
from django.http import HttpResponse
from graph_explorer_platform.plugin_manager import PluginManager
from graph_explorer_platform.graph_service import GraphService
from django.shortcuts import render
from django.shortcuts import render, redirect
from django.views.decorators.http import require_POST
from django.http import Http404
from django.contrib import messages



def home(request):
    config=apps.get_app_config("explorer")
    plugin_manager=config.plugin_manager

    workspace_manager=config.workspace_manager   
 

    sources=plugin_manager.get_data_sources()
    visualizers=plugin_manager.get_visualizers()




    
    context={
        "sources":sources,
        "visualizers":visualizers,
        "graph_html":None,
        "error":None
    }

    if request.method=="POST":
        source_id=request.POST.get("source_id")
        visualizer_id=request.POST.get("visualizer_id")
        file=request.FILES.get("file")

        try:
            source=plugin_manager.get_data_source(source_id)
            visualizer=plugin_manager.get_visualizer(visualizer_id)
        except KeyError:
            context["error"]="Selected plugin does not exist"
        else:
            service = GraphService(source, visualizer)

            params = {}

            if file is not None:
                params["file"] = file

            previous_workspace = workspace_manager.get_active_workspace()

            workspace = workspace_manager.create_workspace(
                source.name,
                service
            )

            try:
                workspace.load(params)

            except ValueError as error:
                workspace_manager.remove_workspace(workspace.id)

                if previous_workspace is not None:
                    workspace_manager.set_active_workspace(
                        previous_workspace.id
                    )

                messages.error(request, str(error))

            else:
                messages.success(request, "Graph successfully loaded")

            return redirect("explorer:home")
        
    active_workspace=workspace_manager.get_active_workspace()

    if active_workspace is not None and context["graph_html"]is None:
        context["graph_html"]=active_workspace.render()
    
    context["workspaces"]=workspace_manager.get_all_workspaces()
    context["active_workspace"]=active_workspace

    return render(request,"explorer/home.html",context)



@require_POST
def switch_workspace(request,workspace_id):
    config=apps.get_app_config("explorer")
    workspace_manager=config.workspace_manager

    try:
        workspace_manager.set_active_workspace(workspace_id)
    except ValueError:
        raise Http404("Workspace does not exist")
    
    return redirect("explorer:home")

@require_POST
def close_workspace(request,workspace_id):
    config=apps.get_app_config("explorer")
    workspace_manager=config.workspace_manager

    try:
        workspace_manager.remove_workspace(workspace_id)
    except ValueError:
        raise Http404("Workspace does not exist")
    
    return redirect("explorer:home")


@require_POST
def search_graph(request,workspace_id):
    config=apps.get_app_config("explorer")
    manager=config.workspace_manager

    try:
        workspace=manager.get_workspace(workspace_id)
    except ValueError:
        raise Http404("workspace does not exists")
    
    query=request.POST.get("query","").strip()

    if not query:
        messages.error(request,"Search query cannot be emty")
        return redirect("explorer:home")
    
    workspace.search(query)

    return redirect("explorer:home")

@require_POST
def filter_graph(request, workspace_id):
    config = apps.get_app_config("explorer")
    manager = config.workspace_manager

    try:
        workspace = manager.get_workspace(workspace_id)
    except ValueError:
        raise Http404("Workspace does not exist")

    expression = request.POST.get("expression", "").strip()

    if not expression:
        messages.error(request, "Filter expression cannot be empty")
        return redirect("explorer:home")

    try:
        workspace.filter(expression)
    except ValueError as error:
        messages.error(request, str(error))

    return redirect("explorer:home")


@require_POST
def reset_graph(request,workspace_id):
    config=apps.get_app_config("explorer")
    manager=config.workspace_manager

    try:
        workspace=manager.get_workspace(workspace_id)
    except ValueError:
        raise Http404("Workspace does not exist")
    
    workspace.reset()
    messages.success(request,"graph successfully reset")
    return redirect("explorer:home")





