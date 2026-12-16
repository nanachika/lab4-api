from django.db import models


class Category(models.Model):
    name = models.CharField('Название категории', max_length=100, db_index=True)

    class Meta:
        ordering = ['name', 'pk']
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'

    def __str__(self):
        return self.name


class Women(models.Model):
    title = models.CharField('Заголовок', max_length=200)
    content = models.TextField('Текст', blank=True)
    time_create = models.DateTimeField('Время создания', auto_now_add=True)
    time_update = models.DateTimeField('Время изменения', auto_now=True)
    is_published = models.BooleanField('Опубликовано', default=True)
    cat = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name='women',
        verbose_name='Категория',
    )

    class Meta:
        ordering = ['-time_create', 'pk']
        verbose_name = 'Запись'
        verbose_name_plural = 'Записи'

    def __str__(self):
        return self.title
