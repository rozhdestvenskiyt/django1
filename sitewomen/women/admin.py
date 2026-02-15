from django.contrib import admin,messages
from .models import Women, Category


"""class LastUpdateFilter(admin.SimpleListFilter):
    title = 'Последние обновление'
    parameter_name = 'update_date'

    def lookups(self, request, model_admin):
        return [
            ('update_date_after' , 'Обновление после 10'),
            ('update_date_before' , 'Обновления до 10'),
        ]

    def queryset(self, request, queryset):
        if self.value() == 'update_date_after':
            return queryset.filter(time_update__gte='2025-09-10')
        elif self.value() == 'update_date_before':
            return queryset.filter(time_update__lt='2025-09-10')


class DataFilter(admin.SimpleListFilter):
    title = 'Дата опублиуования'
    parameter_name = 'create_date'

    def lookups(self, request, model_admin):
        return [
            ('after' , 'Статьи после 10-го сентября'),
            ('before' , 'Статьи до 10-го сенятбря'),
        ]

    def queryset(self, request, queryset):
        if self.value() == 'after':
            return queryset.filter(time_create__gt='2025-09-10')
        elif self.value() == 'before':
            return queryset.filter(time_create__lt='2025-09-10')"""




class MarriedFilter(admin.SimpleListFilter):
    title = 'Статус женщин'
    parameter_name = 'status'

    def lookups(self, request, model_admin):
        return [
            ('married' , 'Замужем'),
            ('single' , 'Не замужем')
        ]

    def queryset(self, request, queryset):
        if self.value() == 'married':
            return queryset.filter(husband__isnull=False)
        elif self.value() == 'single':
            return queryset.filter(husband__isnull=True)


@admin.register(Women)
class WomenAdmin(admin.ModelAdmin):
    fields = ['title' , 'content', 'slug' , 'cat' , 'husband','tags']
    # readonly_fields = ['slug']
    prepopulated_fields = {'slug':('title',)}
    filter_horizontal = ['tags']
    list_display = ('title' , 'time_create' , 'is_published','cat','brief_info')
    list_display_links = ('title',)
    ordering = ['-time_create' , 'title']
    list_editable = ('is_published',)
    list_per_page = 100
    actions = ['set_published','set_draft']
    search_fields = ['title__startswith' , 'cat__name']
    list_filter = [MarriedFilter , 'cat__name' , 'is_published']

    @admin.display(description='Краткое описание' , ordering='content')
    def brief_info(self , women: Women):
        return f'Описание {len(women.content)} символов'

    @admin.action(description='Опубликовать выбранные записи')
    def set_published(self , request , queryset):
        count = queryset.update(is_published=Women.Status.PUBLISHED)
        self.message_user(request,f'Изменено {count} записей')

    @admin.action(description='Снять с публицации выбранные записи')
    def set_draft(self, request, queryset):
        count = queryset.update(is_published=Women.Status.DRAFT)
        self.message_user(request, f'{count} снято с публицации записей',  messages.WARNING)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id' , 'name')
    list_display_links = ('id' , 'name')

