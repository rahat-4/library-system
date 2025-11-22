from celery import shared_task

from django.utils import timezone

from .models import Book
from datetime import timedelta


@shared_task
def archive_books_older_than_10_years():
    threshold_date = timezone.now().date() - timedelta(days=365 * 10)
    qs = Book.objects.filter(published_date__lte=threshold_date, is_archived=False)
    updated = qs.update(is_archived=True)
    return {"archived_count": updated}
