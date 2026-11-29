import os

from django.core.management.base import BaseCommand

from pages.models import Page
from blog.models import BlogPage

OUTPUT_DIR = "static_site/pages/"
OUTPUT_DIR_BLOG = f"{OUTPUT_DIR}blog/"


class Command(BaseCommand):
    help = "Export pages and blog pages as md files."

    def handle(self, *args, **options):
        for count, page in enumerate(Page.objects.all(), start=1):
            output_filename = f"{OUTPUT_DIR}{page.slug}.md"
            with open(output_filename, "w") as outfile:
                outfile.write(page.content)
            updated_timestamp = page.updated.timestamp()
            os.utime(output_filename, (updated_timestamp, updated_timestamp))

        for count, blog_page in enumerate(BlogPage.objects.all(), start=1):
            output_filename = (
                f"{OUTPUT_DIR_BLOG}{blog_page.published}-{blog_page.slug}.md"
            )
            with open(output_filename, "w") as outfile:
                outfile.write(
                    f"# {blog_page.title}\n\n*Published {blog_page.published}*\n\n{blog_page.content}"
                )
            updated_timestamp = blog_page.updated.timestamp()
            os.utime(output_filename, (updated_timestamp, updated_timestamp))

            msg = f"{count} blog_Page {blog_page} exported"
            print(msg)
