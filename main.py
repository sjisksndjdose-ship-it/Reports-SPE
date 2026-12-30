# -*- coding: utf-8 -*-
import os
import json
import threading
import time
from kivy.app import App
from kivy.lang import Builder
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.utils import get_color_from_hex
from kivy.properties import StringProperty, NumericProperty, BooleanProperty, ListProperty
from kivy.uix.screenmanager import ScreenManager, Screen, FadeTransition

Window.clearcolor = get_color_from_hex("#0D0D0D")

DATA_FILE = "shadd_altayaf_data.json"

KV = """
#:import get_color_from_hex kivy.utils.get_color_from_hex

<YellowButton@Button>:
    background_normal: ""
    background_color: get_color_from_hex("#FFD600")
    color: get_color_from_hex("#0D0D0D")
    bold: True
    font_size: "16sp"
    size_hint_y: None
    height: "48dp"
    canvas.before:
        Color:
            rgba: get_color_from_hex("#FFD600") if self.state == "normal" else get_color_from_hex("#FFC107")
        RoundedRectangle:
            pos: self.pos
            size: self.size
            radius: [12,]

<DarkCard@BoxLayout>:
    orientation: "vertical"
    padding: "14dp"
    spacing: "10dp"
    size_hint_y: None
    height: self.minimum_height
    canvas.before:
        Color:
            rgba: get_color_from_hex("#1A1A1A")
        RoundedRectangle:
            pos: self.pos
            size: self.size
            radius: [14,]
        Color:
            rgba: get_color_from_hex("#FFD600")
        Line:
            rounded_rectangle: (self.x, self.y, self.width, self.height, 14)
            width: 1

<NavButton@Button>:
    background_normal: ""
    background_color: get_color_from_hex("#141414")
    color: get_color_from_hex("#FFD600")
    font_size: "13sp"
    bold: True

<MainDashboard>:
    BoxLayout:
        orientation: "vertical"
        padding: "12dp"
        spacing: "10dp"

        # Header
        BoxLayout:
            size_hint_y: None
            height: "64dp"
            padding: ["14dp", "8dp"]
            spacing: "10dp"
            canvas.before:
                Color:
                    rgba: get_color_from_hex("#141414")
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [16,]
                Color:
                    rgba: get_color_from_hex("#FFD600")
                Line:
                    rounded_rectangle: (self.x, self.y, self.width, self.height, 16)
                    width: 1.5

            Image:
                source: "icon.png"
                size_hint_x: None
                width: "44dp"
            Label:
                text: "شد داخلي الاطياف"
                font_size: "20sp"
                bold: True
                color: get_color_from_hex("#FFD600")
                halign: "center"
                valign: "middle"
            Label:
                text: app.status_text
                font_size: "12sp"
                color: get_color_from_hex("#00E676") if app.is_running else get_color_from_hex("#AAAAAA")
                size_hint_x: None
                width: "90dp"

        # Stats Row
        BoxLayout:
            size_hint_y: None
            height: "84dp"
            spacing: "10dp"

            DarkCard:
                size_hint_x: 1
                Label:
                    text: "الحسابات"
                    color: get_color_from_hex("#CCCCCC")
                    font_size: "13sp"
                Label:
                    text: str(app.accounts_count)
                    color: get_color_from_hex("#FFD600")
                    font_size: "24sp"
                    bold: True

            DarkCard:
                size_hint_x: 1
                Label:
                    text: "الروابط"
                    color: get_color_from_hex("#CCCCCC")
                    font_size: "13sp"
                Label:
                    text: str(app.links_count)
                    color: get_color_from_hex("#FFD600")
                    font_size: "24sp"
                    bold: True

            DarkCard:
                size_hint_x: 1
                Label:
                    text: "البلاغات"
                    color: get_color_from_hex("#CCCCCC")
                    font_size: "13sp"
                Label:
                    text: str(app.total_reports)
                    color: get_color_from_hex("#FFD600")
                    font_size: "24sp"
                    bold: True

        # Controls Scroll
        ScrollView:
            BoxLayout:
                orientation: "vertical"
                size_hint_y: None
                height: self.minimum_height
                spacing: "12dp"

                DarkCard:
                    Label:
                        text: "روابط الأهداف (رابط في كل سطر)"
                        color: get_color_from_hex("#FFD600")
                        bold: True
                        size_hint_y: None
                        height: "24dp"
                    TextInput:
                        id: links_input
                        hint_text: "https://t.me/channel/123"
                        multiline: True
                        size_hint_y: None
                        height: "100dp"
                        background_color: get_color_from_hex("#0D0D0D")
                        foreground_color: get_color_from_hex("#FFFFFF")
                        cursor_color: get_color_from_hex("#FFD600")
                    YellowButton:
                        text: "حفظ الروابط"
                        on_release: app.save_links(links_input.text)

                DarkCard:
                    Label:
                        text: "إعدادات العملية"
                        color: get_color_from_hex("#FFD600")
                        bold: True
                        size_hint_y: None
                        height: "24dp"
                    BoxLayout:
                        size_hint_y: None
                        height: "44dp"
                        spacing: "10dp"
                        TextInput:
                            id: count_input
                            text: str(app.report_count)
                            hint_text: "العدد"
                            input_filter: "int"
                            background_color: get_color_from_hex("#0D0D0D")
                            foreground_color: get_color_from_hex("#FFD600")
                        TextInput:
                            id: sleep_input
                            text: str(app.sleep_seconds)
                            hint_text: "التأخير (ثانية)"
                            input_filter: "float"
                            background_color: get_color_from_hex("#0D0D0D")
                            foreground_color: get_color_from_hex("#FFD600")
                    TextInput:
                        id: reason_input
                        text: app.reason_text
                        hint_text: "نوع المخالفة / الكليشة"
                        size_hint_y: None
                        height: "70dp"
                        background_color: get_color_from_hex("#0D0D0D")
                        foreground_color: get_color_from_hex("#FFFFFF")
                    YellowButton:
                        text: "حفظ الإعدادات"
                        on_release: app.save_settings(count_input.text, sleep_input.text, reason_input.text)

                DarkCard:
                    Label:
                        text: "التحكم بالتشغيل"
                        color: get_color_from_hex("#FFD600")
                        bold: True
                        size_hint_y: None
                        height: "24dp"
                    BoxLayout:
                        size_hint_y: None
                        height: "50dp"
                        spacing: "10dp"
                        YellowButton:
                            text: "إيقاف" if app.is_running else "بدء التشغيل"
                            on_release: app.toggle_running()
                        Button:
                            text: "مسح الكل"
                            background_normal: ""
                            background_color: get_color_from_hex("#2A2A2A")
                            color: get_color_from_hex("#FF5252")
                            bold: True
                            on_release: app.clear_all()

                DarkCard:
                    Label:
                        text: "السجل المباشر"
                        color: get_color_from_hex("#FFD600")
                        bold: True
                        size_hint_y: None
                        height: "24dp"
                    Label:
                        text: app.log_text
                        color: get_color_from_hex("#E0E0E0")
                        font_size: "12sp"
                        text_size: self.width, None
                        size_hint_y: None
                        height: self.texture_size[1]
"""


class MainDashboard(Screen):
    pass


class ShaddAltayafApp(App):
    title = "شد داخلي الاطياف"
    icon = "icon.png"

    accounts_count = NumericProperty(0)
    links_count = NumericProperty(0)
    total_reports = NumericProperty(0)
    report_count = NumericProperty(1)
    sleep_seconds = NumericProperty(5.0)
    reason_text = StringProperty("مخالفة لشروط استخدام تيليجرام")
    is_running = BooleanProperty(False)
    status_text = StringProperty("متوقف")
    log_text = StringProperty("جاهز للعمل...")

    def build(self):
        self.load_data()
        Builder.load_string(KV)
        sm = ScreenManager(transition=FadeTransition())
        sm.add_widget(MainDashboard(name="dashboard"))
        return sm

    def load_data(self):
        if os.path.exists(DATA_FILE):
            try:
                with open(DATA_FILE, "r", encoding="utf-8") as f:
                    d = json.load(f)
                self.links_count = len(d.get("links", []))
                self.accounts_count = len(d.get("accounts", []))
                self.total_reports = int(d.get("total_reports", 0))
                self.report_count = int(d.get("count", 1))
                self.sleep_seconds = float(d.get("sleep", 5.0))
                self.reason_text = str(d.get("reason", self.reason_text))
            except Exception:
                pass

    def persist_data(self, links=None):
        data = {
            "links": links if links is not None else [],
            "accounts": [],
            "total_reports": self.total_reports,
            "count": self.report_count,
            "sleep": self.sleep_seconds,
            "reason": self.reason_text,
        }
        try:
            with open(DATA_FILE, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
        except Exception as e:
            self.append_log(f"خطأ حفظ البيانات: {e}")

    def append_log(self, msg):
        ts = time.strftime("%H:%M:%S")
        Clock.schedule_once(lambda *_: setattr(self, "log_text", f"[{ts}] {msg}\n" + self.log_text[:1200]))

    def save_links(self, text):
        links = [line.strip() for line in (text or "").splitlines() if line.strip()]
        self.links_count = len(links)
        self.persist_data(links=links)
        self.append_log(f"تم حفظ {len(links)} رابط.")

    def save_settings(self, count_str, sleep_str, reason):
        try:
            self.report_count = max(1, int(count_str or 1))
            self.sleep_seconds = max(5.0, float(sleep_str or 5.0))
        except ValueError:
            self.append_log("تحقق من صحة الأرقام المدخلة.")
            return
        self.reason_text = (reason or "").strip()
        self.persist_data()
        self.append_log(f"تم تحديث الإعدادات: عدد={self.report_count}, تأخير={self.sleep_seconds}s")

    def toggle_running(self):
        if self.is_running:
            self.is_running = False
            self.status_text = "متوقف"
            self.append_log("تم إيقاف العملية.")
        else:
            self.is_running = True
            self.status_text = "يعمل..."
            self.append_log("تم بدء العملية...")
            threading.Thread(target=self._worker_loop, daemon=True).start()

    def _worker_loop(self):
        # Connect your Telethon/Bot backend calls here.
        for i in range(self.report_count):
            if not self.is_running:
                break
            time.sleep(max(0.5, self.sleep_seconds))
            self.append_log(f"دورة #{i + 1} مكتملة.")
        Clock.schedule_once(lambda *_: self._finish_run())

    def _finish_run(self):
        self.is_running = False
        self.status_text = "متوقف"
        self.append_log("انتهت العملية.")

    def clear_all(self):
        self.links_count = 0
        self.report_count = 1
        self.sleep_seconds = 5.0
        self.reason_text = "مخالفة لشروط استخدام تيليجرام"
        self.persist_data(links=[])
        self.append_log("تم مسح جميع الإعدادات والروابط.")


if __name__ == "__main__":
    ShaddAltayafApp().run()
