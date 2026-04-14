from django import forms
from .models import Route, Airport


# ---------------- ROUTE FORM ---------------- #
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


# ---------------- ADD AIRPORT FORM ---------------- #
class AirportForm(forms.ModelForm):
    class Meta:
        model = Airport
        fields = ['name']


# ---------------- SEARCH FORM ---------------- #
class SearchForm(forms.Form):
    airport = forms.ModelChoiceField(
        queryset=Airport.objects.all(),
        empty_label="Select Airport"
    )


# ---------------- SHORTEST PATH FORM ---------------- #
class ShortestForm(forms.Form):
    start = forms.ModelChoiceField(
        queryset=Airport.objects.all(),
        empty_label="Start Airport"
    )

    end = forms.ModelChoiceField(
        queryset=Airport.objects.all(),
        empty_label="End Airport"
    )