import click

from cli.commands.set_telegram_webhook_for_send import set_telegram_webhook


@click.group()
def main():
    pass


main.add_command(set_telegram_webhook)

if __name__ == "__main__":
    main()
