import click

cli = click.Group(
    context_settings={
        "max_content_width": 100,
    },
)
