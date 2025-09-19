from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout

class MagicButtonApp(App):

    def build(self):

        self.count = 0

        self.layout = BoxLayout(orientation="vertical", padding=20, spacing=20)

        self.label = Label(text="Hello Coder!", font_size=24, color = (1,1,1,1))
        self.layout.add_widget(self.label)

        self.button = Button( text="Click Me!",  font_size=24,  background_color=(0.5, 0.7, 1, 1), size_hint=(0.5, 0.3))
        self.button.bind(on_press=self.on_click)
        self.layout.add_widget(self.button)

        return self.layout
    
    def on_click(self,instance):
        
        self.count += 1
        self.label.text = f"Click Count: {self.count}"

MagicButtonApp().run()










