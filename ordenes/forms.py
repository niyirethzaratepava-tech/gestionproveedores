from django import forms
from .models import Evaluacion


class EvaluacionForm(forms.ModelForm):

    class Meta:
        model = Evaluacion

        fields = [
            'proveedor',
            'criterio',
            'calificacion',
            'observacion',
            'estado'
        ]

        widgets = {
            'proveedor': forms.Select(
                attrs={'class': 'form-select'}
            ),

            'criterio': forms.Select(
                attrs={'class': 'form-select'}
            ),

            'calificacion': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'min': 1,
                    'max': 5
                }
            ),

            'observacion': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 3
                }
            ),

            'estado': forms.Select(
                attrs={'class': 'form-select'}
            ),
        }

        labels = {
            'proveedor': 'Proveedor',
            'criterio': 'Criterio de evaluación',
            'calificacion': 'Calificación',
            'observacion': 'Observaciones'
        }

    def clean_calificacion(self):
        calificacion = self.cleaned_data.get('calificacion')

        if calificacion < 1 or calificacion > 5:
            raise forms.ValidationError(
                'La calificación debe estar entre 1 y 5.'
            )

        return calificacion
        