import tkinter as tk
import random
import os

# ===== 設定 =====
DIGIT_MIN = 1
DIGIT_MAX = 9
COUNT = 5
FLASH_TIME = 800  # ミリ秒
SCORE_FILE = "score.txt"
# =================


class FlashAnzanApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🧠 フラッシュ暗算トレーニング")
        self.root.geometry("420x360")

        self.label = tk.Label(root, text="スタートを押してね", font=("Arial", 24))
        self.label.pack(pady=15)

        self.entry = tk.Entry(root, font=("Arial", 16), justify="center")
        self.entry.pack()

        self.result_label = tk.Label(root, text="", font=("Arial", 14))
        self.result_label.pack(pady=5)

        self.score_label = tk.Label(root, text="", font=("Arial", 12))
        self.score_label.pack(pady=5)

        self.start_button = tk.Button(root, text="スタート", command=self.start)
        self.start_button.pack(pady=5)

        self.answer_button = tk.Button(root, text="答える", command=self.check_answer)
        self.answer_button.pack()

        self.numbers = []
        self.index = 0

        self.load_score()
        self.update_score_label()

    # ===== スコア管理 =====
    def load_score(self):
        if os.path.exists(SCORE_FILE):
            with open(SCORE_FILE, "r", encoding="utf-8") as f:
                self.play_count, self.correct_count = map(int, f.read().split(","))
        else:
            self.play_count = 0
            self.correct_count = 0

    def save_score(self):
        with open(SCORE_FILE, "w", encoding="utf-8") as f:
            f.write(f"{self.play_count},{self.correct_count}")

    def update_score_label(self):
        rate = (self.correct_count / self.play_count * 100) if self.play_count > 0 else 0
        self.score_label.config(
            text=f"プレイ回数: {self.play_count}｜正解: {self.correct_count}｜正解率: {rate:.1f}%"
        )

    # ===== ゲーム処理 =====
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
            self.play_count += 1

            if user_answer == correct:
                self.correct_count += 1
                self.result_label.config(text="🎉 正解！！すごい！")
            else:
                self.result_label.config(text=f"😊 正解は {correct}")

            self.save_score()
            self.update_score_label()

        except ValueError:
            self.result_label.config(text="数字を入力してね😊")


# ===== 起動 =====
root = tk.Tk()
app = FlashAnzanApp(root)
root.mainloop()
