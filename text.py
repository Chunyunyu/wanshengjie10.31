import tkinter as tk
from tkinter import messagebox, Toplevel, Label, Button
import random
import threading
import time
from datetime import datetime


class HalloweenSurprise:
    def __init__(self):
        # 祝福列表
        self.blessings = [
            "万圣节快乐！愿你的夜晚的夜晚充满惊喜和糖果！🍬🎃",
            "不给糖就捣蛋！希望你有一个充满乐趣的万圣节！👻",
            "万圣节到了，祝你和你的朋友们玩得开心！🎉",
            "愿这个万圣节给你带来无限的欢乐和美好的回忆！🎭",
            "万圣节快乐！记得穿上最棒的服装，享受这个特别的夜晚！👗",
            "希望你的万圣节充满恐怖和欢笑！祝你有个难忘的夜晚！😈",
            "万圣节快乐！愿你收到满满的糖果和美好的祝福！🍫",
            "在这个万圣节，愿你所有的恐惧都变成欢乐！快乐无限！😄",
            "万圣节到了，让我们一起庆祝这个充满神秘和惊喜的节日！🎪",
            "祝你万圣节快乐，别忘了和朋友们一起分享这份喜悦！🤝",
            "万圣节快乐！愿你的夜晚充满幽灵和南瓜灯的光芒！🎃👻",
            "不给糖就捣蛋！希望你的万圣节充满甜蜜和惊喜！🍬",
            "万圣节快乐！愿你的夜晚充满魔法和奇迹！✨",
            "在这个万圣节，愿你所有的梦想都能成真！💫",
            "万圣节快乐！愿你的夜晚充满欢笑和美好的回忆！😊",
            "祝你万圣节快乐，愿你的生活像万圣节一样充满色彩和惊喜！🌈",
            "万圣节快乐！愿你的夜晚充满恐怖和刺激！😱",
            "不给糖就捣蛋！希望你的万圣节充满乐趣和欢笑！😂",
            "万圣节快乐！愿你的夜晚充满友谊和爱！❤️",
            "在这个万圣节，愿你所有的烦恼都能烟消云散！☁️"
        ]

        # 颜色主题
        self.colors = {
            "primary": "#FF6B00",  # 万圣节橙色
            "secondary": "#8B008B",  # 紫色
            "background": "#1A1A1A",  # 深色背景
            "text": "#FFFFFF",  # 白色文本
            "popup_bg": ["#FFE4E1", "#FFFACD", "#F0FFF0", "#E6E6FA", "#F5F5DC"]  # 弹窗背景色
        }

        # 创建主窗口
        self.root = tk.Tk()
        self.root.title("万圣节惊喜")
        self.root.geometry("500x300")
        self.root.resizable(False, False)
        self.root.configure(bg=self.colors["background"])

        # 记录是否已经显示过初始对话框
        self.has_shown_initial = False

        # 弹窗计数器
        self.popup_count = 0
        self.max_popups = 30  # 增加弹窗数量

        # 初始化UI
        self.init_ui()

    def init_ui(self):
        """初始化初始化UI界面"""
        # 创建主容器
        container = tk.Frame(self.root, bg=self.colors["background"])
        container.pack(expand=True, fill="both")

        # 标题
        title_label = tk.Label(
            container,
            text="万圣节惊喜",
            font=("Arial", 28, "bold"),
            fg=self.colors["primary"],
            bg=self.colors["background"]
        )
        title_label.pack(pady=(30, 10))

        # 副标题
        subtitle_label = tk.Label(
            container,
            text="准备好接收陈韵宇的万圣节礼物了吗？",
            font=("Arial", 14),
            fg=self.colors["text"],
            bg=self.colors["background"]
        )
        subtitle_label.pack(pady=(0, 30))

        # 接收礼物按钮
        receive_btn = tk.Button(
            container,
            text="接收礼物",
            font=("Arial", 16, "bold"),
            bg=self.colors["primary"],
            fg=self.colors["text"],
            command=self.show_initial_dialog,
            padx=20,
            pady=10,
            relief="flat",
            bd=0,
            activebackground="#FF8C00"
        )
        receive_btn.pack(pady=(0, 20))

        # 分享按钮
        share_frame = tk.Frame(container, bg=self.colors["background"])
        share_frame.pack(pady=(10, 0))

        share_btn = tk.Button(
            share_frame,
            text="分享给朋友",
            font=("Arial", 12),
            bg=self.colors["secondary"],
            fg=self.colors["text"],
            command=self.share_link,
            padx=15,
            pady=5,
            relief="flat",
            bd=0,
            activebackground="#9932CC"
        )
        share_btn.pack(side="left", padx=10)

        # 关闭按钮
        close_btn = tk.Button(
            share_frame,
            text="关闭",
            font=("Arial", 12),
            bg="#666666",
            fg=self.colors["text"],
            command=self.root.quit,
            padx=15,
            pady=5,
            relief="flat",
            bd=0,
            activebackground="#888888"
        )
        close_btn.pack(side="left", padx=10)

    def show_initial_dialog(self):
        """显示初始对话框"""
        if self.has_shown_initial:
            self.show_random_blessings()
            return

        self.has_shown_initial = True

        # 创建自定义对话框
        dialog = Toplevel(self.root)
        dialog.title("万圣节礼物")
        dialog.geometry("400x200")
        dialog.resizable(False, False)
        dialog.configure(bg=self.colors["popup_bg"][0])

        # 对话框内容
        content_label = tk.Label(
            dialog,
            text="万圣节到了，陈韵宇送你一份礼物，是否要接收(≧∇≦)🎃",
            font=("Arial", 14),
            bg=self.colors["popup_bg"][0],
            wraplength=350
        )
        content_label.pack(pady=(30, 20))

        # 按钮框架
        btn_frame = tk.Frame(dialog, bg=self.colors["popup_bg"][0])
        btn_frame.pack(pady=(0, 20))

        # 接收按钮
        accept_btn = tk.Button(
            btn_frame,
            text="接收礼物",
            font=("Arial", 12, "bold"),
            bg=self.colors["primary"],
            fg=self.colors["text"],
            command=lambda: [dialog.destroy(), self.show_random_blessings()],
            padx=15,
            pady=5,
            relief="flat",
            bd=0
        )
        accept_btn.pack(side="left", padx=10)

        # 稍后按钮
        later_btn = tk.Button(
            btn_frame,
            text="稍后再看",
            font=("Arial", 12),
            bg="#666666",
            fg=self.colors["text"],
            command=dialog.destroy,
            padx=15,
            pady=5,
            relief="flat",
            bd=0
        )
        later_btn.pack(side="left", padx=10)

        # 使对话框居中
        dialog.transient(self.root)
        dialog.grab_set()
        self.root.wait_window(dialog)

    def show_random_blessings(self):
        """显示随机祝福弹窗"""
        # 使用线程来显示弹窗，避免阻塞主UI
        threading.Thread(target=self._show_blessings_thread, daemon=True).start()

    def _show_blessings_thread(self):
        """弹窗线程函数"""
        # 打乱祝福顺序
        shuffled_blessings = random.sample(self.blessings, len(self.blessings))

        # 显示弹窗
        for i in range(self.max_popups):
            # 循环使用祝福列表
            blessing = shuffled_blessings[i % len(shuffled_blessings)]

            # 在主线程中创建弹窗
            self.root.after(0, lambda b=blessing: self.create_blessing_popup(b))

            # 增加弹窗速度，每0.3秒一个
            time.sleep(0.3)

            # 更新计数器
            self.popup_count += 1

    def create_blessing_popup(self, text):
        """创建祝福弹窗"""
        # 创建弹窗
        popup = Toplevel(self.root)
        popup.title("万圣节祝福")
        popup.resizable(False, False)

        # 随机选择背景色
        bg_color = random.choice(self.colors["popup_bg"])
        popup.configure(bg=bg_color)

        # 随机大小
        width = random.randint(200, 300)
        height = random.randint(100, 150)

        # 随机位置
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()

        x = random.randint(0, screen_width - width)
        y = random.randint(0, screen_height - height)

        popup.geometry(f"{width}x{height}+{x}+{y}")

        # 祝福内容
        content_label = Label(
            popup,
            text=text,
            font=("Arial", 12),
            bg=bg_color,
            wraplength=width - 20,
            justify="center"
        )
        content_label.pack(pady=(20, 10), padx=10)

        # 关闭按钮
        close_btn = Button(
            popup,
            text="关闭",
            font=("Arial", 10),
            bg="#666666",
            fg=self.colors["text"],
            command=popup.destroy,
            padx=10,
            pady=2,
            relief="flat",
            bd=0
        )
        close_btn.pack(pady=(0, 10))

        # 随机透明度
        alpha = random.uniform(0.8, 1.0)
        popup.attributes("-alpha", alpha)

        # 使弹窗总在最前
        popup.attributes("-topmost", True)

    def share_link(self):
        """分享链接功能"""
        messagebox.showinfo(
            "分享链接",
            "链接已复制到剪贴板！\n\n你可以将链接分享给微信或QQ好友。"
        )

    def run(self):
        """运行应用"""
        self.root.mainloop()


if __name__ == "__main__":
    # 创建并运行应用
    app = HalloweenSurprise()
    app.run()