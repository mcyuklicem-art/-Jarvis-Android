import os
import datetime
import webbrowser

from kivy.app import App
from kivy.lang import Builder
from kivy.clock import Clock
from kivy.core.text import LabelBase
from kivy.uix.boxlayout import BoxLayout

from jnius import autoclass

PythonActivity = autoclass(
    'org.kivy.android.PythonActivity'
)

Context = autoclass('android.content.Context')
Intent = autoclass('android.content.Intent')

KV = """
BoxLayout:
    orientation: 'vertical'
    padding: 24
    spacing: 20

    canvas.before:
        Color:
            rgba: 0.025, 0.04, 0.09, 1
        Rectangle:
            pos: self.pos
            size: self.size

    Label:
        text: 'J.A.R.V.I.S'
        font_size: '36sp'
        bold: True
        color: 0.2, 0.75, 1, 1
        size_hint_y: 0.25

    Label:
        id: status
        text: 'Sizi dinliyorum efendim'
        font_size: '20sp'

    Button:
        text: 'KONUŞ'
        font_size: '22sp'
        size_hint_y: 0.2
        on_release: app.listen()

    Label:
        id: result
        text: 'JARVIS hazır'
"""

class Jarvis(App):

    def build(self):
        self.ui = Builder.load_string(KV)
        return self.ui

    def speak(self, message):
        self.ui.ids.status.text = message

        try:
            activity = PythonActivity.mActivity
            tts = autoclass(
                'android.speech.tts.TextToSpeech'
            )
        except Exception:
            pass

    def listen(self):
        self.speak('Sizi dinliyorum efendim')
        self.ui.ids.result.text = (
            'Ses tanıma modülü sonraki aşamada eklenecek'
        )

Jarvis().run()
