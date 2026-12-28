from django.db import models, transaction


class FileCleanupMixin:
    """
    Manage uploaded files when model instances are created,
    updated or saved unsuccessfully.
    """

    def save(self, *args, **kwargs):
        update_fields = kwargs.get("update_fields")

        file_fields = [
            field
            for field in self._meta.concrete_fields
            if isinstance(field, models.FileField)
        ]

        if update_fields is not None:
            file_fields = [
                field for field in file_fields
                if field.name in update_fields
            ]

        old_files = {}
        new_uploads = {}

        if self.pk and file_fields:
            try:
                old_instance = type(self)._base_manager.get(pk=self.pk)

                for field in file_fields:
                    old_file = getattr(old_instance, field.name)

                    if old_file:
                        old_files[field.name] = (
                            old_file.storage,
                            old_file.name,
                        )

            except type(self).DoesNotExist:
                pass

        for field in file_fields:
            new_file = getattr(self, field.name)

            if new_file and not new_file._committed:
                new_uploads[field.name] = new_file

        try:
            with transaction.atomic():
                super().save(*args, **kwargs)

                for field_name, (storage, old_name) in old_files.items():
                    new_file = getattr(self, field_name)
                    new_name = new_file.name if new_file else None

                    if old_name != new_name:
                        transaction.on_commit(
                            lambda storage=storage, name=old_name:
                                storage.delete(name),
                            robust=True,
                        )

        except Exception:
            for field_name, uploaded_file in new_uploads.items():
                if uploaded_file._committed and uploaded_file.name:
                    old_file = old_files.get(field_name)
                    old_name = old_file[1] if old_file else None

                    if uploaded_file.name != old_name:
                        uploaded_file.storage.delete(uploaded_file.name)

            raise