from django.contrib import admin
from .models import Pet


@admin.register(Pet)
class PetAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'name',
        'pet_type',
        'breed',
        'gender',
        'status',
        'vaccinated',
        'owner',
        'created_at',
    )

    list_filter = (
        'pet_type',
        'gender',
        'vaccinated',
        'status',
        'created_at',
    )

    search_fields = (
        'name',
        'breed',
        'location',
        'owner__username',
    )

    ordering = ('-created_at',)

    readonly_fields = ('created_at',)

    fieldsets = (
        ('Pet Information', {
            'fields': (
                'owner',
                'pet_type',
                'name',
                'breed',
                'age',
                'gender',
            )
        }),

        ('Details', {
            'fields': (
                'description',
                'image',
                'location',
                'vaccinated',
                'status',
            )
        }),

        ('System Information', {
            'fields': (
                'created_at',
            )
        }),
    )