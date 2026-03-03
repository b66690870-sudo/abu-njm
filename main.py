from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.label import Label
import subprocess

class AbuNjmHackerApp(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation='vertical', **kwargs)
        self.add_widget(Label(text='ABU NJM GPT - HACKER EDITION', font_size='25sp', color=(1, 0.8, 0, 1)))
        
        self.output = TextInput(text='[Terminal Ready...]', readonly=True, background_color=(0,0,0,1), foreground_color=(0,1,0,1))
        self.add_widget(self.output)
        
        self.cmd_input = TextInput(hint_text='Enter Hacker Command...', multiline=False)
        self.add_widget(self.cmd_input)
        
        run_btn = Button(text='RUN COMMAND', background_color=(1, 0, 0, 1))
        run_btn.bind(on_press=self.execute)
        self.add_widget(run_btn)

    def execute(self, instance):
        command = self.cmd_input.text
        try:
            res = subprocess.check_output(command, shell=True, stderr=subprocess.STDOUT)
            self.output.text = res.decode('utf-8')
        except Exception as e:
            self.output.text = str(e)

class MainApp(App):
    def build(self):
        return AbuNjmHackerApp()

if __name__ == '__main__':
    MainApp().run()
