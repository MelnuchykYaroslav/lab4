from colorama import Fore, Style, init
def use_colorama():
    init(autoreset=True)
    return f"{Fore.GREEN}Colorama: Цей текст зеленого кольору!{Style.RESET_ALL}"