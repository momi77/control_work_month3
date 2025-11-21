import flet as ft
from db import main_db

def main(page: ft.Page):
    page.title = "Список покупок"
    page.theme_mode = ft.ThemeMode.DARK

    shop_list = ft.Column(spacing=10)
    filter_type = 'all'

    def load_shop():
        shop_list.controls.clear()
        for shop_id, shop_text, completed in main_db.get_shops(filter_type):
            shop_list.controls.append(
                create_shop_row(
                    shop_id=shop_id,
                    shop_text=shop_text,
                    completed=completed
                )
            )
        page.update()

    def create_shop_row(shop_id, shop_text, completed):
        shop_field = ft.TextField(
            value = shop_text,
            expand = True,
            read_only = True
        )
        
        checkbox_shop = ft.Checkbox(
            value=bool(completed),
            on_change=lambda e: toggle_shop(shop_id, e.control.value)
        )
    
        def enable_edit(_):
            shop_field.read_only = False
            shop_field.update()

        edit_button = ft.IconButton(
            icon=ft.Icons.EDIT,
            on_click=enable_edit
        )

        
        def save_task(_):
            main_db.update_shop(shop_id=shop_id, new_shop=shop_field.value)
            shop_field.read_only = True
            shop_field.update()
            page.update()                   
        
        save_button = ft.IconButton(
            icon=ft.Icons.SAVE,
            on_click=save_task
            )

    
        def delete_task(_):
            main_db.delete_shop(shop_id=shop_id)
            shop_list.controls.remove(row_shop)
            page.update()

        delete_button = ft.IconButton(
            icon=ft.Icons.DELETE_FOREVER_SHARP,
            icon_color=ft.Colors.RED_900,
            on_click=delete_task
            )

        row_shop = ft.Row([
            checkbox_shop,
            shop_field,
            edit_button,
            save_button,
            delete_button
            ])

        return row_shop
        
    def toggle_shop(shop_id, is_completed):
        main_db.update_shop(shop_id=shop_id, completed=int(is_completed))
        load_shop()

    def add_shop(_):
        if shop_input.value:
            shop = shop_input.value
            shop_id = main_db.add_shop(shop)


        
            shop_list.controls.append(
                create_shop_row(shop_id=shop_id, shop_text=shop, completed=0)
            )

            shop_input.value = None
            page.update()

    def set_filter(filter_value):
        nonlocal filter_type
        filter_type = filter_value
        load_shop()


    filter_buttons = ft.Row([
        ft.ElevatedButton(
            "Все",
            icon=ft.Icons.ALL_INBOX,
            on_click=lambda e: set_filter('all'),
            color=ft.Colors.BLUE_700
        ),
        ft.ElevatedButton(
            "Купленно",
            icon=ft.Icons.CHECK_BOX,
            on_click=lambda e: set_filter('completed'),
            color=ft.Colors.GREEN_700
        ),
        ft.ElevatedButton(
            "Не купленно",
            icon=ft.Icons.STOP_OUTLINED,
            on_click=lambda e: set_filter('uncompleted'),
            color=ft.Colors.YELLOW_700
        ),
    ], alignment=ft.MainAxisAlignment.SPACE_AROUND)

    shop_input = ft.TextField(label="Введите продукты!", expand=True, on_submit=add_shop)
    shop_button = ft.IconButton(ft.Icons.SEND, on_click=add_shop)

    page.add(
        ft.Row([shop_input, shop_button]),
        filter_buttons,
        shop_list
    )

    load_shop()

if __name__ == "__main__":
    main_db.init_db()
    ft.app(target=main)
