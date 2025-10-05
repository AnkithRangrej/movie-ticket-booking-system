from django.urls import path
from .views import BookSeatView, CancelBookingView, MyBookingsView

urlpatterns = [
    path('<int:pk>/book/', BookSeatView.as_view(), name='book-seat'),
    path('<int:pk>/cancel/', CancelBookingView.as_view(), name='cancel-booking'),
    path('', MyBookingsView.as_view(), name='my-bookings'),
]
