from django import forms
from .models import Venue, Event, Reservation

class VenueForm(forms.ModelForm):
    class Meta:
        model = Venue
        fields = ['name', 'city', 'address', 'capacity', 'contact_email', 'indoor']
        labels = {
            'name': 'Nombre',
            'city': 'Ciudad',
            'address': 'Dirección',
            'capacity': 'Capacidad',
            'contact_email': 'Email de Contacto',
            'indoor': 'Interior',
        }
        error_messages = {
            'name': {
                'required': 'Necesitamos saber el nombre del lugar.',
                'min_length': 'El nombre del lugar debe ser más largo.',
            },
            'contact_email': {
                'invalid': 'Por favor ingresa un correo electrónico válido para poder contactarte.',
            },
            'capacity': {
                'required': 'La capacidad es obligatoria.',
                'min_value': 'Un lugar no puede tener una capacidad menor a 1.',
            }
        }

class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['title', 'category', 'description', 'event_date', 'price', 'total_seats', 'available_seats', 'venue']
        labels = {
            'title': 'Título',
            'category': 'Categoría',
            'description': 'Descripción',
            'event_date': 'Fecha del Evento',
            'price': 'Precio',
            'total_seats': 'Plazas Totales',
            'available_seats': 'Plazas Disponibles',
            'venue': 'Lugar',
        }
        widgets = {
            'event_date': forms.DateInput(attrs={'type': 'date'}),
        }
        error_messages = {
            'title': {
                'required': '¡Sin título nadie encontrará tu evento!',
                'min_length': 'Tu título necesita un poco más de detalle.',
            },
            'event_date': {
                'required': '¡No olvides decirnos cuándo ocurre!',
            },
            'price': {
                'min_value': 'No pagamos a la gente por asistir a nuestros eventos.',
            }
        }

class ReservationForm(forms.ModelForm):
    class Meta:
        model = Reservation
        fields = ['event', 'quantity', 'status']
        labels = {
            'event': 'Evento',
            'quantity': 'Cantidad',
            'status': 'Estado',
        }
        error_messages = {
            'event': {
                'required': 'Debes seleccionar un evento para reservar.',
            },
            'quantity': {
                'required': 'Dinos cuántas plazas necesitas.',
                'min_value': 'Necesitas reservar al menos 1 plaza.',
            },
            'status': {
                'invalid_choice': 'Ese no es un estado de reserva válido.',
            }
        }
        
    def clean_quantity(self):
        quantity = self.cleaned_data.get('quantity')
        event = self.cleaned_data.get('event')
        
        if quantity and event:
            if quantity > event.available_seats:
                raise forms.ValidationError(f"Solo hay {event.available_seats} plazas disponibles.")
        return quantity
