from django.urls import path,include
from rest_framework import routers
from .views import (UserProfileViewSet, CountryListViewSet, CountryDetailViewSet,
                    CityListViewSet, CityDetailViewSet, HotelListViewSet, HotelDetailViewSet, ServiceViewSet,
                    ImageHotelViewSet, RoomViewSet, ImageRoomViewSet, ReviewViewSet, BookingHotelViewSet,
                    CustomLoginView, RegisterView, LogoutView)


router = routers.DefaultRouter()

router.register(r'user_profile', UserProfileViewSet, basename='user-profile')
router.register(r'service',ServiceViewSet, basename='service')
router.register(r'image_hotel', ImageHotelViewSet, basename='image_hotel')
router.register(r'room', RoomViewSet, basename='room')
router.register(r'image_room', ImageRoomViewSet, basename='image_room')
router.register(r'review', ReviewViewSet, basename='review')
router.register(r'booking_hotel', BookingHotelViewSet, basename='booking_hotel')


urlpatterns = [
    path('', include(router.urls)),

    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),

    path('country/', CountryListViewSet.as_view(), name='country-list'),
    path('country/<int:pk>/', CountryDetailViewSet.as_view(), name='country-detail'),

    path('city/', CityListViewSet.as_view(), name='city-list'),
    path('city/<int:pk>/', CityDetailViewSet.as_view(), name='city-detail'),

    path('hotel/', HotelListViewSet.as_view(), name='hotel-list'),
    path('hotel/<int:pk>/', HotelDetailViewSet.as_view(), name='hotel-detail'),

]
