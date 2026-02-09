import tkinter as tk
import random
import os
from datetime import date
import matplotlib.pyplot as plt

# ===== 設定 =====
DIGIT_MIN = 1
DIGIT_MAX = 9
COUNT = 5
FLASH_TIME = 800  # ミリ秒
SCORE_FILE = "daily_score.txt"
# =================


class FlashAnzanApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🧠 フラッシュ暗算トレーニング")
        self.root.geometry("450x420")

        self.label = tk.Label(root, text="スタートを押してね", font=("Arial", 24))
        self.label.pack(pady=10)

        self.entry = tk.Entry(root, font=("Arial", 16), justify="center")
        self.entry.pack()

        self.result_label = tk.Label(root, text="", font=("Arial", 14))
        self.result_label.pack(pady=5)

        self.score_label = tk.Label(root, text="", font=("Arial", 12))
        self.score_label.pack(pady=5)

        self.start_button = tk.Button(root, text="スタート", command=self.start)
        self.start_button.pack(pady=5)

        self.answer_button = tk.Button(root, text="答える", command=self.check_answer)
        self.answer_button.pack(pady=5)

        self.graph_button = tk.Button(root, text="📈 成長グラフを見る", command=self.show_graph)
        self.graph_button.pack(pady=10)

        self.numbers = []
        self.index = 0

        self.load_scores()
        self.update_score_label()

    # ===== スコア管理（日付別） =====
    def load_scores(self):
        self.scores = {}
        if os.path.exists(SCORE_FILE):
            with open(SCORE_FILE, "r", encoding="utf-8") as f:
                for line in f:
                    d, play, correct = line.strip().split(",")
                    self.scores[d] = [int(play), int(correct)]

    def save_scores(self):
        with open(SCORE_FILE, "w", encoding="utf-8") as f:
            for d, v in self.scores.items():
                f.write(f"{d},{v[0]},{v[1]}\n")

    def update_today_score(self, correct):
        today = str(date.today())
        if today not in self.scores:
            self.scores[today] = [0, 0]

        self.scores[today][0] += 1
        if correct:
            self.scores[today][1] += 1

        self.save_scores()

    def update_score_label(self):
        today = str(date.today())
        if today in self.scores:
            play, correct = self.scores[today]
            rate = correct / play * 100 if play > 0 else 0
            self.score_label.config(
                text=f"今日 {today}｜プレイ:{play} 正解:{correct} 正解率:{rate:.1f}%"
            )
        else:
            self.score_label.config(text=f"今日 {today}｜まだプレイしていません")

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
            correct_sum = sum(self.numbers)

            if user_answer == correct_sum:
                self.result_label.config(text="🎉 正解！！")
                self.update_today_score(True)
            else:
                self.result_label.config(text=f"😊 正解は {correct_sum}")
                self.update_today_score(False)

            self.update_score_label()

        except ValueError:
            self.result_label.config(text="数字を入力してね😊")

    # ===== グラフ表示 =====
    def show_graph(self):
        dates = sorted(self.scores.keys())
        rates = []

        for d in dates:
            play, correct = self.scores[d]
            rate = correct / play * 100 if play > 0 else 0
            rates.append(rate)

        plt.figure()
        plt.plot(dates, rates, marker="o")
        plt.xlabel("日付")
        plt.ylabel("正解率 (%)")
        plt.title("📈 フラッシュ暗算 成長グラフ")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()


# ===== 起動 =====
root = tk.Tk()
app = FlashAnzanApp(root)
root.mainloop()
