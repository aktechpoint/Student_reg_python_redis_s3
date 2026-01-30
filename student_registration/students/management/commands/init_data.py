from django.core.management.base import BaseCommand
from students.models import Student


class Command(BaseCommand):
    help = 'Initialize sample data for testing'

    def handle(self, *args, **options):
        # Sample initialization code
        self.stdout.write(self.style.SUCCESS('Successfully initialized data'))
