import flet as ft

class AppShopCoffe(ft.Container):
    def __init__(self, page):
        super().__init__()
        self.page=page
        self.color_coffe="#b9894b"
        self.bg_color = "#0c0f14"
        self.container_color="#141821"
        self.nav_coffe = "#18191b"
        self.page.spacing = 5
        self.page.padding=5
        self.page.bgcolor=self.bg_color
        self.page.fonts = {"Poppins":"Poppins-Regular.ttf"}
        self.page.theme = ft.Theme(scrollbar_theme=ft.ScrollbarTheme(thum_color=self.color_coffe),
                                    font_family="Poppins"
)
        
        self.page.add(
            ft.Column(expand=True,
                controls=[
                    ft.Stack(
                        expand=True,
                        controls=[
                            
                        ]
                    ),
                    ft.Stack(
                        height=60,
                        controls=[
                            
                        ]
                    )
                ])
        )
        