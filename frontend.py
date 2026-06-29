from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput

class MovieApp(App):
    def build(self):
        self.title= 'Movieo'
        return MainScreen()

class MainScreen(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'vertical'

        self.label = Label(text='Welcome to Movieo')
        self.add_widget(self.label)

        self.search_input = TextInput(hint_text='Search for a movie...')
        self.add_widget(self.search_input)

        self.search_button = Button(text='Search')
        self.search_button.bind(on_press=self.search_movie)
        self.add_widget(self.search_button)

    def search_movie(self, instance):
        # Placeholder function to handle movie search
        pass

if __name__ == '__main__':
    MovieApp().run()
