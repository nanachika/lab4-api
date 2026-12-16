from rest_framework import serializers

from .models import Women


class WomenSerializer(serializers.ModelSerializer):
    """Сериализатор для read-only выдачи списка записей.

    Поле ``cat_id`` явно отдаёт идентификатор категории, как требуется
    в лабораторной работе (аналог ``cat_id`` из лекции 7).
    """

    cat_id = serializers.IntegerField(read_only=True)
    cat_name = serializers.CharField(source='cat.name', read_only=True)

    class Meta:
        model = Women
        fields = (
            'id',
            'title',
            'content',
            'cat_id',
            'cat_name',
            'is_published',
            'time_create',
            'time_update',
        )
