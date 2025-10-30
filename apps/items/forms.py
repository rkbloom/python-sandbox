from django import forms
from .models import Item
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Submit


class ItemForm(forms.ModelForm):
    class Meta:
        model = Item
        fields = ['name', 'type', 'price', 'cost', 'description', 'image']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.form_enctype = 'multipart/form-data'
        self.helper.add_input(Submit('submit', 'Save Item', css_class='btn btn-primary'))

    def clean(self):
        cleaned_data = super().clean()
        price = cleaned_data.get('price')
        cost = cleaned_data.get('cost')

        if price and cost and cost > price:
            raise forms.ValidationError("Cost cannot be greater than price.")

        return cleaned_data