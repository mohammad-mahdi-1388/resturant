from django import forms
from . import models

class BookingForm(forms.ModelForm):
    class Meta:
        model=models.Reservation
        fields="__all__"
        widgets={
            'DateTime':forms.TextInput(
                attrs={
                    'class':'control datetimepicker-input',
                    'id':'datetime',
                    'data-target':'#date3',
                    'data-toggle':'datetimepicker'
                }
            ),
            'Other':forms.Textarea(
                attrs={
                    'style':'height: 100px'
                }
            )
        }
        
    def __init__(self, *args, **kwargs):
            super(BookingForm, self).__init__(*args, **kwargs)
            for i in self.fields:
                self.fields[i].widget.attrs.update({'class': 'form-control','value':''})
                