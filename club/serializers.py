from rest_framework import serializers
from .models import Membership
from .models import Booking

class MembershipSerializer(serializers.ModelSerializer):
    image = serializers.SerializerMethodField()
    features = serializers.SerializerMethodField()

    class Meta:
        model = Membership
        fields = [
            'id',
            'title',
            'price',
            'description',
            'features',
            'image',
        ]

    def get_image(self, obj):
        if obj.image:
            request = self.context.get('request')
            return request.build_absolute_uri(obj.image.url)
        return None

    def get_features(self, obj):
        """
        Приводим features к List[str],
        даже если в БД List[List[str]]
        """
        result = []

        if isinstance(obj.features, list):
            for item in obj.features:
                if isinstance(item, list) and len(item) > 0:
                    result.append(str(item[0]))
                elif isinstance(item, str):
                    result.append(item)

        return result

    
class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = '__all__'