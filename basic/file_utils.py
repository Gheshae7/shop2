from django.db import transaction


def delete_instance_files(instance):
    """
    Delete all files belonging to a model instance
    after the database transaction commits.
    """
    for field in instance._meta.concrete_fields:
        if not hasattr(field, "storage"):
            continue

        file = getattr(instance, field.name)

        if not file or not file.name:
            continue

        storage = file.storage
        name = file.name

        transaction.on_commit(
            lambda storage=storage, name=name: storage.delete(name),
            robust=True,
        )