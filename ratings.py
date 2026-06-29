from kivy.uix.popup import Popup
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
import requests

from moviesdatabase import search_movie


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
        if result['results']:
            movie = result['results'][0]
            self.results_label.text = movie['title']

            # Add a button to rate the movie
            rate_button = Button(text='Rate this movie')
            rate_button.bind(on_press=lambda x: self.rate_movie(movie['id']))
            self.add_widget(rate_button)

            # Add a button to discuss the movie
            discuss_button = Button(text='Discuss this movie')
            discuss_button.bind(on_press=lambda x: self.discuss_movie(movie['id']))
            self.add_widget(discuss_button)

    def rate_movie(self, movie_id):
        # Placeholder for rating logic
        rate_popup = Popup(title='Rate Movie', content=Label(text='Rate this movie!'), size_hint=(0.5, 0.5))
        rate_popup.open()

    def discuss_movie(self, movie_id):
        # Placeholder for discussion logic
        discuss_popup = Popup(title='Discuss Movie', content=Label(text='Discuss this movie!'), size_hint=(0.5, 0.5))
        discuss_popup.open()
