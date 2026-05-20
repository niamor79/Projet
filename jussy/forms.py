from django import forms
from .models import ct

class ctForm(forms.ModelForm):
    from django import forms
from .models import ct


class ctForm(forms.ModelForm):
    class Meta:
        model = ct
        fields = '__all__'

        widgets = {
            'redacteur': forms.TextInput(),
            'verificateur': forms.TextInput(),
            'approbateur': forms.TextInput(),
            'reference': forms.TextInput(),
            'date_crea': forms.DateInput(attrs={'type': 'date'}),
            'date_maj': forms.DateInput(attrs={'type': 'date'}),
            'date_controle': forms.DateInput(attrs={'type': 'date'}),
            'produit': forms.TextInput(),
            'fournisseur': forms.TextInput(),
            'quantite': forms.NumberInput(),
            'observation_1': forms.Textarea(attrs={'rows': 1}),
            'observation_2': forms.Textarea(attrs={'rows': 1}),
            'observation_3': forms.Textarea(attrs={'rows': 1}),
            'lot': forms.TextInput(),
            'dlc': forms.TextInput(),
            'temperature_5': forms.TextInput(),

            'decision': forms.RadioSelect(choices=[(('accept', 'Acceptation'),'refus', 'Refus'),]),
            'remarques': forms.Textarea(attrs={'rows': 3}),
        }

