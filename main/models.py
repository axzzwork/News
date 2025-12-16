from django.db import models

# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length = 100, verbose_name = 'Название')
    slug = models.SlugField(unique = True, verbose_name = 'URL-адрес')

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'

class News(models.Model):
    title = models.CharField(max_length = 200, verbose_name = 'Заголовок')
    slug = models.SlugField(unique = True, verbose_name = 'URL-адрес')
    excerpt = models.TextField(max_legth = 300, blanck = True, verbose_name = 'Анонс')
    content = models.TextField(verbose_name = 'Текст')
    image = models.ImageField(upload_to='news/', blanck = True, null = True, verbose_name = 'Изображение')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name = 'news', verbose_name = 'Категория')
    author = models.CharField(max_length=100, verbose_name = 'Автор')
    published_at = models.DateTimeField(auto_now = True, verbose_name = 'Опубликовано')
    is_published = models.BooleanField(default = 0, verbose_name = 'Публикация')
    views = models.PositiveIntegerField(default = 0, verbose_name='Просмотры')

    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name = 'Новость'
        verbose_name_plural = 'Новости'
        ordering = ['-published_at']