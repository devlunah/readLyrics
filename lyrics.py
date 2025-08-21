import sys
import time

def printLyrics():
    print()
    print()
    lyrics = [
        ("They told me all of my cages were mental", 0.09, 0.2),
        ("So i got wasted like all my potential", 0.09, 0.5),
        ("And my words shoot to kill when I'm mad", 0.08, 0.1),
        ("I have a lot of regrets about that", 0.08, 0.09),
        ("I was so ahead of the curve", 0.08, 0.1),
        ("the curve became a sphere", 0.07, 0.09),
        ("Fell behind all my classmates,", 0.07, 0.2),
        ("and I ended up here,", 0.07, 0.08),
        ("Pouring out my heart to a stranger", 0.07, 0.09),
        ("But I didn't pour the whiskey", 0.08, 0.1),
        ("I just wanted you to know", 0.09, 1.0),
        ("That this is me trying", 0.09, 1.5),
        ("I just wanted you to know", 0.09, 1.0),
        ("That this is me trying", 0.09, 2.0),
        ("At least I'm trying", 0.15, 1.0),

    ]

    for line, char_delay, line_delay in lyrics:
        for char in line:
            print(char, end='')
            sys.stdout.flush()
            time.sleep(char_delay)
        print()
        time.sleep(line_delay)
        
printLyrics()



# sys.stdout.flush() - força a saída imediata no console
# lyrics é uma lista de tuplas (linha, atraso_por_caractere)
# print(char, end='') - escreve o caractere sem quebrar linha
# sleep(char_delay) - pausa entre caracteres (efeito de digitação)
# time.sleep(delays[i]) - aplica a pausa de fim de verso
# Cada linha demora: n_caracteres * 0.15s + delay_final_da_linha