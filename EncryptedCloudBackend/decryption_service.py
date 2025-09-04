import colorama
from colorama import Fore, Back, Style

# Initialize colorama
colorama.init()

translation = {
    'p': 'F',
    'M': 'L',
    'L': 'A',
    'k': 'G',
    'l': 'I',
    'g': 'm',
    'F': 'a',
    'f': 'w',
    'K': 'e',
    's': 'v',
    'N': 'l',
    'd': 'f',
    'c': 'y',
    'Q': 's',
    'w': 'k',
    'P': 'n',
    'a': 'd',
    'u': 'r',
    't': 'U',
    'z': 'i',
    'q': 'J',
    'H': 'h',
    'U': 't',
    'G': 'b',
    'J': 'g',
    'o': 'u',
    'C': 'O',
    'O': 'j',
    'A': 'H',
    'T': 'K',
    'v': 'D',
    'b': 'T',
    'D': 'c',
    'i': 'p',
    'E': 'o',
    'r': 'W',
    'n': 'N',
    'B': 'z',
    'R': 'q',
    'e': 'S',
    'h': 'x',
    'I': 'Y',
    'x': 'R',
    'm': 'M',
    'y': 'B',
    'S': 'E',
    'j': 'C',
}

cipher_text = ''
with open('cipher.txt', 'rt', encoding='ascii') as file:
    cipher_text = file.read().strip()

for char in cipher_text:
    if char in translation.keys():
        # Print translated character in green text with yellow background
        # print(Back.YELLOW + Fore.GREEN + translation[char] + Style.RESET_ALL, end='')
        print(translation[char], end='')
        continue
    print(char, end='')