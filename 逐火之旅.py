import tkinter as tk
import random
import sys
import pygame  # 播放背景音乐

class Philia093:
    def __init__(self):
        self.batch_window = []
        self.single_window = None

        # 初始化 pygame 音频
        pygame.mixer.init()
        self.bgm_loaded = False

        self.tip_icon_map = {
            '从此刻起将不再有离别': 'icos/13.ico',
            '[门关月]，我令游离的足迹以此同谐': 'icos/1.ico',
            '[平衡月]，我让秩序成为自由的基石': 'icos/2.ico',
            '[长夜月]，我将记忆织作群星': 'icos/3.ico',
            '[耕耘月]，我化作不朽的脊梁': 'icos/5.ico',
            '[欢喜月]，我举杯将虚无驱散': 'icos/4.ico',
            '[长昼月]，我让晨昏变作存护的微光': 'icos/6.ico',
            '[自由月]，我毁灭这命运的枷锁': 'icos/7.ico',
            '[收获月]，我教愚人启蒙知识': 'icos/8.ico',
            '[拾线月]，我吐露金丝编织纯美': 'icos/9.ico',
            '[纷争月]，我成为永恒巡猎的荣光': 'icos/10.ico',
            '[哀悼月]，我令死亡不再是均衡的终点': 'icos/11.ico',
            '[机缘月]，我令欢愉遍撒黎明': 'icos/12.ico',
            '明天见': 'icos/13.ico',
        }

        self.tip_bg_map = {
            '从此刻起将不再有离别': 'bgs/13.png',
            '[门关月]，我令游离的足迹以此同谐': 'bgs/1.png',
            '[平衡月]，我让秩序成为自由的基石': 'bgs/2.png',
            '[长夜月]，我将记忆织作群星': 'bgs/3.png',
            '[耕耘月]，我化作不朽的脊梁': 'bgs/4.png',
            '[欢喜月]，我举杯将虚无驱散': 'bgs/5.png',
            '[长昼月]，我让晨昏变作存护的微光': 'bgs/6.png',
            '[自由月]，我毁灭这命运的枷锁': 'bgs/7.png',
            '[收获月]，我教愚人启蒙知识': 'bgs/8.png',
            '[拾线月]，我吐露金丝编织纯美': 'bgs/9.png',
            '[纷争月]，我成为永恒巡猎的荣光': 'bgs/10.png',
            '[哀悼月]，我令死亡不再是均衡的终点': 'bgs/11.png',
            '[机缘月]，我令欢愉遍撒黎明': 'bgs/12.png',
            '明天见': 'bgs/13.png',
        }

        self.tip_bg_images = {}
        for tip, path in self.tip_bg_map.items():
            try:
                self.tip_bg_images[tip] = tk.PhotoImage(file=path)
            except Exception as e:
                print(f"加载背景图片失败：{path} -> {e}")
                self.tip_bg_images[tip] = None

    def start_bgm(self):
        try:
            if not self.bgm_loaded:
                pygame.mixer.music.load("昔涟.mp3")  #  mp3 文件
                self.bgm_loaded = True
            pygame.mixer.music.play(-1)  # -1 表示无限循环播放
        except Exception as e:
            print("背景音乐加载/播放失败：", e)

    def stop_bgm(self):
        """停止背景音乐"""
        try:
            pygame.mixer.music.stop()
            pygame.mixer.quit()
        except Exception:
            pass

    def show_single_tip(self):
        self.single_window = tk.Toplevel()
        self.single_window.title('逐火之旅')

        screen_width = self.single_window.winfo_screenwidth()
        screen_height = self.single_window.winfo_screenheight()
        window_width = 350
        window_height = 120
        x=(screen_width - window_width) // 2
        y=(screen_height - window_height) // 2
        self.single_window.geometry('%dx%d+%d+%d' % (window_width, window_height, x, y))

        self.single_window.iconbitmap('icos/13.ico')

        tip = "因你而在,如我所书"
        bg = 'skyblue'
        label = tk.Label(
            self.single_window,
            text=tip,
            bg=bg,
            font=('微软雅黑', 14),
            wraplength=320,
            justify=tk.CENTER,
        )
        label.pack(fill='both', expand=True)

        self.single_window.bind('<space>',self.on_space_global)
        self.single_window.attributes('-topmost', True)
        self.single_window.protocol("WM_DELETE_WINDOW", self.start_batch_tips)


    def create_batch_window(self,count):
        if count <=0 :
            return

        window = tk.Toplevel()
        self.batch_window.append(window)

        screen_width = window.winfo_screenwidth()
        screen_height = window.winfo_screenheight()
        window_width = 350
        window_height = 120
        x=random.randrange(0,screen_width-window_width)
        y=random.randrange(0,screen_height-window_height)
        window.title('逐火之旅')
        window.geometry('%dx%d+%d+%d' % (window_width, window_height, x, y))
        tips = [
            '从此刻起将不再有离别',
            '[门关月]，我令游离的足迹以此同谐',
            '[平衡月]，我让秩序成为自由的基石',
            '[拾线月]，我吐露金丝编织纯美',
            '[欢喜月]，我举杯将虚无驱散',
            '[收获月]，我教愚人启蒙知识',
            '[机缘月]，我令欢愉遍撒黎明',
            '[纷争月]，我成为永恒巡猎的荣光',
            '[哀悼月]，我令死亡不再是均衡的终点',
            '[长昼月]，我让晨昏变作存护的微光',
            '[耕耘月]，我化作不朽的脊梁',
            '[长夜月]，我将记忆织作群星',
            '[自由月]，我毁灭这命运的枷锁',
            # '歌颂「公正之称」刻律德拉，您赐的下律法，仲裁善恶，让「秩序」成为自由的基石',
            # '歌颂「黄金之茧」阿格莱雅，您吐露的金丝，编织「纯美」，令孤独的灵魂，邂逅浪漫',
            # '歌颂「裂分之枝」阿那克萨戈拉斯，您在理性的树上，结出硕果，教我们在缺憾中，启蒙「智识',
            # '歌颂「满溢之杯」海列屈拉，您将海洋养成甘醇，令宴会的每一次举杯，都将「虚无」驱散',
            # '歌颂「晨昏之眼」雅辛忒丝，您撒下的彩虹，让晨曦与晚霞，都变作「存护」的微光',
            # '歌颂「翻飞之币」赛法利娅，您的每一次旋转，映出命运的可能，令「欢愉」诡计，照亮前路黎明',
            # '歌颂「天谴之矛」迈德漠斯，您是刺破仇恨与暴戾的纷争，是永恒「巡猎」的荣光',
            # '歌颂「灰黯之手」遐蝶，您温柔地引渡死亡，令它不再是「均衡」的终点，而是安宁地归乡',
            # '歌颂「磐岩之脊」丹恒，您是山脉，是「不朽」的脊梁，您沉默的身躯，便是我们跨越大地的坦途',
            # '歌颂「永夜之帷」三月七，您为我们珍藏起岁月，将「记忆」织成繁星，绣于无垠的裙摆之上',
            '明天见'
        ]
        tip = random.choice(tips)

        icon_path = self.tip_icon_map.get(tip)
        if icon_path:
            try:
                window.iconbitmap(icon_path)
            except Exception as e:
                print("设置图标失败：", e)

        # bg_color = [
        #     'lightpink','skyblue','lightgreen','lavender','lightyellow',
        #     'plum','coral','bisque','aquamarine',
        # ]
        bg_img = self.tip_bg_images.get(tip)

        label = tk.Label(
            window,
            text=tip,
            image=bg_img,
            compound='center',
            fg='white',
            font=('微软雅黑', 14),
        )
        label.pack(fill='both', expand=True)

        window.bind('<space>', self.on_space_global)
        window.attributes('-topmost', True)
        if count > 1:
            window.after(150, self.create_batch_window, count-1)

    def start_batch_tips(self):
        if self.single_window:
            self.single_window.destroy()
            self.single_window = None

        self.create_batch_window(150)

    def on_space_global(self, event=None):
        # 退出程序停背景音乐
        self.stop_bgm()

        if self.single_window:
            self.single_window.destroy()

        for window in self.batch_window:
            try:
                window.destroy()
            except:
                pass

        sys.exit()

if __name__ == '__main__':
    root = tk.Tk()
    root.withdraw()  # 隐藏掉真正的 Tk 主窗口
    philia093 = Philia093()
    philia093.start_bgm()  # 启动 GUI 的同时开始播放背景音乐
    philia093.show_single_tip()
    root.mainloop()




























