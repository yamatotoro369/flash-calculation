import tkinter as tk
import random

# ===== 設定 =====
DIGIT_MIN = 1
DIGIT_MAX = 9
COUNT = 5
FLASH_TIME = 800  # ミリ秒
# =================


class FlashAnzanApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🧠 フラッシュ暗算トレーニング")
        self.root.geometry("400x300")

        self.label = tk.Label(root, text="スタートを押してね", font=("Arial", 24))
        self.label.pack(pady=20)

        self.entry = tk.Entry(root, font=("Arial", 16))
        self.entry.pack()

        self.result_label = tk.Label(root, text="", font=("Arial", 14))
        self.result_label.pack(pady=10)

        self.start_button = tk.Button(root, text="スタート", command=self.start)
        self.start_button.pack(pady=5)

        self.answer_button = tk.Button(root, text="答える", command=self.check_answer)
        self.answer_button.pack()

        self.numbers = []
        self.index = 0

    def start(self):
        self.numbers = [random.randint(DIGIT_MIN, DIGIT_MAX) for _ in range(COUNT)]
        self.index = 0
        self.entry.delete(0, tk.END)
        self.result_label.config(text="")
        self.show_number()

    def show_number(self):
        if self.index < len(self.numbers):
            self.label.config(text=str(self.numbers[self.index]))
            self.index += 1
            self.root.after(FLASH_TIME, self.show_number)
        else:
            self.label.config(text="合計はいくつ？")

    def check_answer(self):
        try:
            user_answer = int(self.entry.get())
            correct = sum(self.numbers)

            if user_answer == correct:
                self.result_label.config(text="🎉 正解！！")
            else:
                self.result_label.config(text=f"正解は {correct}")

        except:
            self.result_label.config(text="数字を入力してね")



# ===== 起動 =====
root = tk.Tk()
app = FlashAnzanApp(root)
root.mainloop()
