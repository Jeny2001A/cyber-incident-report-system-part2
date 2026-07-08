from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponseForbidden
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from .models import Incident
from .forms import IncidentForm



def register(request):

    if request.method == 'POST':

        form = UserCreationForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect('login')

    else:

        form = UserCreationForm()


    return render(
        request,
        'registration/register.html',
        {
            'form': form
        }
    )



@login_required
def home(request):

    if request.method == 'POST':

        form = IncidentForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect('home')

    else:

        form = IncidentForm()


    incidents = Incident.objects.all()


    return render(
        request,
        'incidents/home.html',
        {
            'form': form,
            'incidents': incidents,
        }
    )



@login_required
def incident_detail(request, incident_id):

    incident = get_object_or_404(
        Incident,
        id=incident_id
    )


    return render(
        request,
        'incidents/detail.html',
        {
            'incident': incident
        }
    )



@login_required
def incident_edit(request, incident_id):

    incident = get_object_or_404(
        Incident,
        id=incident_id
    )


    # Solo administrador puede editar
    if not request.user.is_superuser:

        return HttpResponseForbidden(
            "403 Forbidden: Only the administrator can edit incidents."
        )


    if request.method == 'POST':

        form = IncidentForm(
            request.POST,
            instance=incident
        )


        if form.is_valid():

            form.save()

            return redirect('home')


    else:

        form = IncidentForm(
            instance=incident
        )


    return render(
        request,
        'incidents/form.html',
        {
            'form': form,
            'incident': incident,
        }
    )



@login_required
def incident_delete(request, incident_id):

    incident = get_object_or_404(
        Incident,
        id=incident_id
    )


    # Solo administrador puede eliminar
    if not request.user.is_superuser:

        return HttpResponseForbidden(
            "403 Forbidden: Only the administrator can delete incidents."
        )


    if request.method == 'POST':

        incident.delete()

        return redirect('home')


    return render(
        request,
        'incidents/delete.html',
        {
            'incident': incident
        }
    )