from django.urls import path
from .views import delete_booking, membership_list
from .views import BookingView

urlpatterns = [
    path('memberships/', membership_list),
    path('bookings/', BookingView.as_view()),
    path('bookings/<int:booking_id>/cancel/', delete_booking),

]
