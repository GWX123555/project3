"""Create demo users and two starter posts for the assignment demonstration."""

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from blogs.models import BlogPost

User = get_user_model()


class Command(BaseCommand):
    help = 'Create demo accounts Mina (superuser) and Kai, plus two starter posts.'

    def handle(self, *args, **options):
        mina, created = User.objects.get_or_create(
            username='Mina',
            defaults={'is_staff': True, 'is_superuser': True},
        )
        if created:
            mina.set_password('Mina12345!')
            mina.save()
        else:
            mina.is_staff = True
            mina.is_superuser = True
            mina.save()

        kai, created = User.objects.get_or_create(username='Kai')
        if created:
            kai.set_password('Kai12345!')
            kai.save()

        starters = [
            ('Why I Started Learning Django', 'My first notes on building a blog with Django and Python.'),
            ('My Study Plan for This Term', 'I plan to practice web development every week and publish short summaries.'),
        ]
        for title, text in starters:
            BlogPost.objects.get_or_create(title=title, defaults={'text': text, 'owner': mina})

        self.stdout.write(self.style.SUCCESS(
            'Demo ready: Mina / Mina12345! (superuser), Kai / Kai12345! and 2 starter posts.'
        ))
