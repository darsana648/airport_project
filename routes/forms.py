from django import forms
from .models import Route, Airport


class RouteForm(forms.ModelForm):
    from_airport = forms.ModelChoiceField(
        queryset=Airport.objects.all(),
        empty_label="Select From Airport"
    )

    to_airport = forms.ModelChoiceField(
        queryset=Airport.objects.all(),
        empty_label="Select To Airport"
    )

    class Meta:
        model = Route
        fields = ['from_airport', 'to_airport', 'distance']


class AirportForm(forms.ModelForm):
    class Meta:
        model = Airport
        fields = ['name']


class SearchForm(forms.Form):
    airport = forms.ModelChoiceField(
        queryset=Airport.objects.all(),
        empty_label="Select Airport"
    )


class ShortestForm(forms.Form):
    start = forms.ModelChoiceField(
        queryset=Airport.objects.all(),
        empty_label="Start Airport"
    )

    end = forms.ModelChoiceField(
        queryset=Airport.objects.all(),
        empty_label="End Airport"
    )