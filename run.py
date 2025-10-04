import rushrunning

from ilbuilder_cli import Cli


@rushrunning.launch
def run():
    cli = Cli()
    cli.run()


if __name__ == '__main__':
    run()
