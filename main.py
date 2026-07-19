#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
激活码生成器 - Android APK 版
"""
import hashlib
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.core.clipboard import Clipboard
from kivy.metrics import dp
from kivy.utils import platform

PRIVATE_KEY = "KUCOOL_CLEANER_2026_V6"


class ActivationLayout(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=dp(30), spacing=dp(12), **kwargs)

        title = Label(text="激活码生成器", font_size=dp(24), bold=True, halign="center",
                      size_hint_y=None, height=dp(50))
        self.add_widget(title)

        subtitle = Label(text="电商数据清洗工具 · 商业版", font_size=dp(14),
                         halign="center", size_hint_y=None, height=dp(25),
                         opacity=0.7)
        self.add_widget(subtitle)

        self.add_widget(Label(text="机器码 (Machine Code):", font_size=dp(15),
                              halign="left", size_hint_y=None, height=dp(25)))

        self.mc_input = TextInput(
            text="", font_size=dp(18), halign="center",
            size_hint_y=None, height=dp(52),
            hint_text="输入客户发来的16位机器码",
            write_tab=False
        )
        self.add_widget(self.mc_input)

        btn = Button(
            text="生成激活码", font_size=dp(18), bold=True,
            size_hint_y=None, height=dp(55),
            background_color=(0.18, 0.49, 0.20, 1),
            background_normal=""
        )
        btn.bind(on_press=self.generate)
        self.add_widget(btn)

        self.add_widget(Label(text="激活码:", font_size=dp(15),
                              halign="left", size_hint_y=None, height=dp(25)))

        self.result_input = TextInput(
            text="", font_size=dp(22), halign="center",
            size_hint_y=None, height=dp(52), readonly=True,
            hint_text="点击「生成」后显示激活码",
            foreground_color=(0.78, 0.16, 0.16, 1)  # 红色
        )
        self.add_widget(self.result_input)

        copy_btn = Button(
            text="📋 复制激活码", font_size=dp(16),
            size_hint_y=None, height=dp(50),
            background_color=(0.36, 0.42, 0.75, 1),
            background_normal=""
        )
        copy_btn.bind(on_press=self.copy_code)
        self.add_widget(copy_btn)

        self.status = Label(text="", font_size=dp(12), halign="center",
                            size_hint_y=None, height=dp(25))
        self.add_widget(self.status)

    def generate(self, btn):
        mc = self.mc_input.text.strip().upper()
        if len(mc) != 16 or not all(c in "0123456789ABCDEF" for c in mc):
            self.status.text = "❌ 格式错误：机器码应为16位大写十六进制 (0-9, A-F)"
            return
        code = hashlib.md5((mc + PRIVATE_KEY).encode()).hexdigest()[:16].upper()
        self.result_input.text = code
        self.status.text = "✅ 激活码已生成，已自动复制"
        try:
            Clipboard.copy(code)
        except:
            pass

    def copy_code(self, btn):
        if self.result_input.text:
            try:
                Clipboard.copy(self.result_input.text)
                self.status.text = "✅ 已复制到剪贴板"
            except:
                self.status.text = "❌ 复制失败，请手动选中复制"


class ActivationApp(App):
    def build(self):
        self.title = "激活码生成器"
        return ActivationLayout()


if __name__ == "__main__":
    ActivationApp().run()
