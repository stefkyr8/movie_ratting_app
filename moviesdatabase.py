import requests
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput

TMDB_API_KEY = 'your_tmdb_api_key'

def search_movie(query):
    url = f'https://api.themoviedb.org/3/search/movie?api_key={TMDB_API_KEY}&query={query}'
    response = requests.get(url)
    return response.json()

class MainScreen(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'vertical'

        self.label = Label(text='Welcome to the Movie App')
        self.add_widget(self.label)

        self.search_input = TextInput(hint_text='Search for a movie...')
        self.add_widget(self.search_input)

        self.search_button = Button(text='Search')
        self.search_button.bind(on_press=self.search_movie)
        self.add_widget(self.search_button)

        self.results_label = Label(text='')
        self.add_widget(self.results_label)

    def search_movie(self, instance):
        query = self.search_input.text
        result = search_movie(query)
        self.results_label.text = str(result)  # Display raw result for now
