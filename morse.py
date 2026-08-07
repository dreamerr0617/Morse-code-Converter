import tkinter as tk
from tkinter import messagebox

# 딕셔너리 데이터 (기존 데이터 활용)
MORSE_CODE_DICT = {'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.', 'F': '..-.', 'G': '--.', 'H': '....',
                  'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..', 'M': '--', 'N': '-.', 'O': '---', 'P': '.--.',
                  'Q': '--.-', 'R': '.-.', 'S': '...', 'T': '-', 'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-',
                  'Y': '-.--', 'Z': '--..', '1': '.----', '2': '..---', '3': '...--', '4': '....-', '5': '.....',
                  '6': '-....', '7': '--...', '8': '---..', '9': '----.', '0': '-----', ', ': '--..--', '.': '.-.-.-',
                  '?': '..--..', '/': '-..-.', '-': '-....-', '(': '-.--.', ')': '-.--.-'}

REVERSED_MORSE_CODE_DICT = {v: k for k, v in MORSE_CODE_DICT.items()}


# --- 변환 함수 (작성하신 로직 반영) ---
def word_to_morse():
   word = entry_input.get().upper().strip()
   if not word: return

   try:
       new = ""
       for char in word:
           if char != ' ':
               new += MORSE_CODE_DICT[char] + ' '
           else:
               new += '  '  # 공백은 세 칸으로 구분
       text_result.delete("1.0", tk.END)
       text_result.insert(tk.END, new.strip())
   except KeyError:
       messagebox.showerror("오류", "변환할 수 없는 문자가 포함되어 있습니다.")


def morse_to_word():
   morse = entry_input.get().strip()
   if not morse: return

   try:
       ml = morse.split()
       new = ""
       for m in ml:
           new += REVERSED_MORSE_CODE_DICT[m]
       text_result.delete("1.0", tk.END)
       text_result.insert(tk.END, new)
   except KeyError:
       messagebox.showerror("오류", "올바르지 않은 모스 부호입니다.")


# --- GUI 구성 ---
root = tk.Tk()
root.title("모스 부호 변환기")
root.geometry("450x400")
root.configure(bg="#f0f0f0")

# 제목
lbl_title = tk.Label(root, text="Morse Code Converter", font=("Arial", 18, "bold"), bg="#f0f0f0", fg="#333")
lbl_title.pack(pady=20)

# 입력창 레이블
lbl_input = tk.Label(root, text="여기에 입력하세요:", bg="#f0f0f0")
lbl_input.pack()

# 입력창 (Entry)
entry_input = tk.Entry(root, width=40, font=("Arial", 12), bd=2, relief="flat")
entry_input.pack(pady=10)

# 버튼 영역
frame_btn = tk.Frame(root, bg="#f0f0f0")
frame_btn.pack(pady=10)

btn_to_morse = tk.Button(frame_btn, text="알파벳 → 모스", width=15, bg="#4CAF50", fg="white",
                        relief="flat", command=word_to_morse)
btn_to_morse.grid(row=0, column=0, padx=5)

btn_to_word = tk.Button(frame_btn, text="모스 → 알파벳", width=15, bg="#2196F3", fg="white",
                       relief="flat", command=morse_to_word)
btn_to_word.grid(row=0, column=1, padx=5)

# 결과창 레이블
lbl_output = tk.Label(root, text="변환 결과:", bg="#f0f0f0")
lbl_output.pack(pady=(10, 0))

# 결과창 (Text) - 복사가 가능하도록 Text 위젯 사용
text_result = tk.Text(root, width=40, height=5, font=("Arial", 12, "bold"), bd=2, relief="flat")
text_result.pack(pady=10)

root.mainloop()

