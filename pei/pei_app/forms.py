from django import forms

class FormsItemPEI(forms.Form):
    descricao = forms.CharField(max_length=500)
    prazo = forms.DateField()