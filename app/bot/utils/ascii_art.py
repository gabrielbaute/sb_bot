from pyfiglet import Figlet
from app.config import Config

def build_title(name: str) -> str:
    figlet = Figlet(font="ansi_shadow", width=80, justify="center")
    ascii_art = figlet.renderText(name)
    return ascii_art

def get_banner(name: str) -> str:
    title = build_title(name)
    banner = f'''
\n
{title}
A bot for managing your audiobookshelf server.
v{Config.VERSION}
    '''
    return banner