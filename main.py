import json
from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout
from kivy.uix.image import Image
from kivy.graphics import Color, RoundedRectangle
from kivy.core.window import Window

Window.clearcolor = (0.95, 0.95, 0.95, 1)

with open("menu.json", "r", encoding="utf-8") as f:
    PRODUCTOS = json.load(f)["productos"]


class Tarjeta(BoxLayout):
    def __init__(self, nombre, precio, imagen=None, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'horizontal'
        self.padding = 10
        self.spacing = 10
        self.size_hint_y = None
        self.height = 90

        with self.canvas.before:
            Color(1, 1, 1, 1)
            self.rect = RoundedRectangle(radius=[15])

        self.bind(pos=self.update_rect, size=self.update_rect)

        if imagen:
            self.add_widget(Image(source=imagen, size_hint=(0.3, 1)))

        info = BoxLayout(orientation='vertical')
        info.add_widget(Label(text=nombre, bold=True, color=(0, 0, 0, 1)))
        info.add_widget(Label(text=f"L {precio}", color=(0.2, 0.6, 0.2, 1)))

        self.add_widget(info)

    def update_rect(self, *args):
        self.rect.pos = self.pos
        self.rect.size = self.size


class InicioScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = BoxLayout(orientation='vertical', padding=30, spacing=20)

        titulo = Label(text="Restaurante Mi Delicia",
                       font_size='28sp',
                       color=(0.2, 0.2, 0.2, 1))

        boton = Button(text="Ver Menú",
                       size_hint=(1, 0.2),
                       background_color=(0.9, 0.3, 0.2, 1))
        boton.bind(on_press=lambda x: setattr(self.manager, 'current', 'categorias'))

        layout.add_widget(titulo)
        layout.add_widget(boton)
        self.add_widget(layout)


class CategoriasScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = BoxLayout(orientation='vertical', padding=15, spacing=10)

        header = Label(text="Categorías", font_size='24sp', size_hint=(1, 0.1))
        layout.add_widget(header)

        categorias = sorted(set(p["categoria"] for p in PRODUCTOS))

        for cat in categorias:
            btn = Button(text=cat,
                         size_hint=(1, 0.15),
                         background_color=(0.2, 0.5, 0.8, 1))
            btn.bind(on_press=self.ir_productos)
            layout.add_widget(btn)

        self.add_widget(layout)

    def ir_productos(self, instance):
        self.manager.get_screen("productos").cargar_productos(instance.text)
        self.manager.current = "productos"


class ProductosScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.layout = BoxLayout(orientation='vertical', padding=10, spacing=10)

        self.titulo = Label(text="", font_size='22sp', size_hint=(1, 0.1))
        self.layout.add_widget(self.titulo)

        self.scroll = ScrollView()
        self.grid = GridLayout(cols=1, spacing=10, size_hint_y=None)
        self.grid.bind(minimum_height=self.grid.setter('height'))
        self.scroll.add_widget(self.grid)

        self.layout.add_widget(self.scroll)

        volver = Button(text="Volver",
                        size_hint=(1, 0.1),
                        background_color=(0.7, 0.2, 0.2, 1))
        volver.bind(on_press=lambda x: setattr(self.manager, 'current', 'categorias'))
        self.layout.add_widget(volver)

        self.add_widget(self.layout)

    def cargar_productos(self, categoria):
        self.titulo.text = f"{categoria}"
        self.grid.clear_widgets()

        for p in PRODUCTOS:
            if p["categoria"] == categoria:
                tarjeta = Tarjeta(
                    nombre=p["nombre"],
                    precio=p["precio"],
                )
                self.grid.add_widget(tarjeta)


class MenuApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(InicioScreen(name="inicio"))
        sm.add_widget(CategoriasScreen(name="categorias"))
        sm.add_widget(ProductosScreen(name="productos"))
        return sm


if __name__ == "__main__":
    MenuApp().run()