import rushlib.launch as launch

from ilbuilder_cli import Cli


@launch.launch
def run():
    cli = Cli()
    cli.run()


if __name__ == '__main__':
    run()
