from django.db import models
from django.core.validators import MinLengthValidator, MinValueValidator
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
import datetime
from django.utils import timezone

class Venue(models.Model):
    name = models.CharField(max_length=150, validators=[MinLengthValidator(3)], verbose_name="Nombre")
    city = models.CharField(max_length=100, validators=[MinLengthValidator(2)], verbose_name="Ciudad")
    address = models.CharField(max_length=255, blank=True, verbose_name="Dirección")
    capacity = models.IntegerField(validators=[MinValueValidator(1)], verbose_name="Capacidad")
    contact_email = models.EmailField(verbose_name="Email de Contacto")
    indoor = models.BooleanField(default=True, verbose_name="Interior")

    class Meta:
        verbose_name = "Lugar"
        verbose_name_plural = "Lugares"

    def clean(self):
        super().clean()
        if self.capacity is not None and self.capacity <= 0:
            raise ValidationError({'capacity': 'La capacidad debe ser mayor a 0.'})
        if self.name and len(self.name) < 3:
            raise ValidationError({'name': 'El nombre es demasiado corto.'})

    def __str__(self):
        return f"{self.name} ({self.city})"

class Event(models.Model):
    CATEGORY_CHOICES = [
        ('music', 'Música'),
        ('sports', 'Deportes'),
        ('theater', 'Teatro'),
        ('conference', 'Conferencia'),
        ('cumpleanos', 'Cumpleaños'),
        ('boda', 'Boda'),
        ('reunion', 'Reunión'),
        ('cena', 'Cena con amigos'),
        ('other', 'Otro'),
    ]
    title = models.CharField(max_length=200, validators=[MinLengthValidator(5)], verbose_name="Título")
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='other', verbose_name="Categoría")
    description = models.TextField(verbose_name="Descripción")
    event_date = models.DateField(verbose_name="Fecha del Evento")
    price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0.0)], verbose_name="Precio")
    total_seats = models.IntegerField(validators=[MinValueValidator(1)], verbose_name="Plazas Totales")
    available_seats = models.IntegerField(validators=[MinValueValidator(0)], verbose_name="Plazas Disponibles")
    venue = models.ForeignKey(Venue, on_delete=models.CASCADE, related_name='events', verbose_name="Lugar")

    class Meta:
        verbose_name = "Evento"
        verbose_name_plural = "Eventos"

    def clean(self):
        super().clean()
        if self.event_date and self.event_date < datetime.date.today():
            raise ValidationError({'event_date': 'La fecha del evento no puede estar en el pasado.'})
        if self.total_seats is not None and self.total_seats <= 0:
            raise ValidationError({'total_seats': 'El total de plazas debe ser mayor a 0.'})
        if self.available_seats is not None and self.available_seats < 0:
            raise ValidationError({'available_seats': 'Las plazas disponibles no pueden ser negativas.'})
        if self.available_seats is not None and self.total_seats is not None:
            if self.available_seats > self.total_seats:
                raise ValidationError({'available_seats': 'Las plazas disponibles no pueden superar el total de plazas.'})

        if self.venue is not None and self.total_seats is not None:
            if self.total_seats > self.venue.capacity:
                raise ValidationError({'total_seats': 'El total de plazas no puede superar la capacidad del lugar.'})

    def __str__(self):
        return self.title

class Reservation(models.Model):
    STATUS_CHOICES = [
        ('PE', 'Pendiente'),
        ('CO', 'Confirmada'),
        ('CA', 'Cancelada'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reservations', verbose_name="Usuario")
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='reservations', verbose_name="Evento")
    reservation_date = models.DateField(auto_now_add=True, verbose_name="Fecha de Reserva")
    quantity = models.IntegerField(validators=[MinValueValidator(1)], verbose_name="Cantidad")
    status = models.CharField(max_length=2, choices=STATUS_CHOICES, default='PE', verbose_name="Estado")

    class Meta:
        verbose_name = "Reserva"
        verbose_name_plural = "Reservas"

    def clean(self):
        super().clean()
        if self.quantity is not None and self.quantity < 1:
            raise ValidationError({'quantity': 'La cantidad debe ser de al menos 1.'})
        
        if self.event_id and self.quantity is not None and self.pk is None:
            pass
            
        if self.event_id and self.event.event_date:
            today = datetime.date.today()
            if today > self.event.event_date:
                raise ValidationError('No se puede reservar un evento en el pasado.')
                
        if self.pk is not None:
            old_res = Reservation.objects.get(pk=self.pk)
            if old_res.status == 'CA' and self.status != 'CA':
                raise ValidationError({'status': 'No se puede descancelar una reserva.'})

    def __str__(self):
        return f"{self.user.username} - {self.event.title} ({self.quantity})"

