from django import forms

class CalculatorForm(forms.Form):
    CALCULATOR_CHOICES = [
        ("basic", "Basic Calculator"),
        ("scientific", "Scientific Calculator"),
    ]

    calculator_type = forms.ChoiceField(
        choices=CALCULATOR_CHOICES,
        widget=forms.RadioSelect,
        label="Choose Calculator"
    )

    expression = forms.CharField(
        max_length=200,
        required=True,
        widget=forms.TextInput(attrs={
            "placeholder": "Enter calculation here",
            "id": "expression-field"  # important for JS
        })
    )
