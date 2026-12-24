"""Utilities common to all administration panels."""

from django.contrib import admin
from django.http import HttpRequest


class BaseAdmin(admin.ModelAdmin):
    """Parent class with attributes common to all CAL-ACCESS data models."""

    save_on_top = True

    def get_readonly_fields(self, *args: object, **kwargs: object) -> list[str]:
        """Make all fields read only.

        Args:
            *args: Ignored. Accepted to match Django's signature.
            **kwargs: Ignored. Accepted to match Django's signature.

        Returns:
            The names of every field on the model.
        """
        return [f.name for f in self.model._meta.fields]

    def get_search_fields(self, request: HttpRequest) -> list[str]:
        """Search all fields that aren't a ForeignKey field.

        Args:
            request: The current admin request.

        Returns:
            The names of every field that is not a relation.
        """
        return [f.name for f in self.model._meta.fields if not f.is_relation]
