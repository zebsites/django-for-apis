from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):
    """
    Custom user model that extends the default Django user model.
    This can be used to add additional fields or methods in the future.
    """

    pass
    # Add any additional fields here if needed

    def __str__(self):
        return self.username
