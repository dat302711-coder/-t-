import time
import sys
from colorama import init, Fore, Style
import random


init()


lyrics = [
    ("Vùng trời đêm đông từng đong đếm", 2.735, 0.744),
    ("Hàng ngàn ngôi sao dìu em đến", 2.688, 0.612),
    ("Mình ngồi nơi đây, giữa yêu thương vơi đầy", 3.317, 0.329),
    ("Sao chưa xiết đôi bàn tay?", 2.175, 1.061),
    ("Giọt sương âm thầm giăng mây rét đôi vai gầy", 2.977, 0.415),
    ("Và trên con đường em đi tuyết rơi", 2.562, 0.923),
    ("Tựa thân anh này em ơi làn hơi ấm nhất trên đời", 2.982, 0.219),
    ("Rét thế nào cũng ko làm buốt tim em", 2.954, 0.0),  
]


colors = [Fore.RED, Fore.GREEN, Fore.YELLOW, Fore.BLUE, Fore.MAGENTA, Fore.CYAN, Fore.WHITE]

def typewriter_line(line, duration):
    delay = duration / len(line)
    color = random.choice(colors)
    for char in line:
        sys.stdout.write(color + char + Style.RESET_ALL)
        sys.stdout.flush()
        time.sleep(delay)
    print() 

def main():
    print("\n🎵 Bắt đầu phát lời bài hát...\n")
    for line, duration, pause in lyrics:
        typewriter_line(line, duration)
        time.sleep(pause)

if __name__ == "__main__":
    main()
    
