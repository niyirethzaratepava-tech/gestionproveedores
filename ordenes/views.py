print("🔥 ESTE VIEWS SE ESTÁ CARGANDO")

from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator

from .models import Evaluacion
from .forms import EvaluacionForm

def lista_evaluaciones(request):
    qs = Evaluacion.objects.select_related(
        'proveedor',
        'criterio'
    )

    paginator = Paginator(qs, 10)

    evaluaciones = paginator.get_page(
        request.GET.get('page')
    )

    return render(
        request,
        'ordenes/lista.html',
        {'evaluaciones': evaluaciones}
    )


def crear_evaluacion(request):
    if request.method == 'POST':
        form = EvaluacionForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('ordenes:lista')

    else:
        form = EvaluacionForm()

    return render(
        request,
        'ordenes/formulario.html',
        {
            'form': form,
            'titulo': 'Nueva Evaluación'
        }
    )


def editar_evaluacion(request, pk):
    evaluacion = get_object_or_404(
        Evaluacion,
        pk=pk
    )

    if request.method == 'POST':
        form = EvaluacionForm(
            request.POST,
            instance=evaluacion
        )

        if form.is_valid():
            form.save()
            return redirect('ordenes:lista')

    else:
        form = EvaluacionForm(instance=evaluacion)

    return render(
        request,
        'ordenes/formulario.html',
        {
            'form': form,
            'titulo': 'Editar Evaluación'
        }
    )


def eliminar_evaluacion(request, pk):
    evaluacion = get_object_or_404(
        Evaluacion,
        pk=pk
    )

    if request.method == 'POST':
        evaluacion.delete()
        return redirect('ordenes:lista')

    return render(
        request,
        'ordenes/confirmar_eliminar.html',
        {'evaluacion': evaluacion}
    )