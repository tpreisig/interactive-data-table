import reflex as rx
import pandas as pd

# Sample data
data = [
    {"id": 1, "name": "Alice Smith", "email": "alice@example.com", "age": 28},
    {"id": 2, "name": "Jack Johnson", "email": "johnson@example.com", "age": 34},
    {"id": 3, "name": "Charlie Brown", "email": "charlie@example.com", "age": 19},
    {"id": 4, "name": "Diana Lee", "email": "diana@example.com", "age": 45},
    {"id": 5, "name": "Muffrin Carbenthaler", "email": "carbenthaler@example.com", "age": 39},
    {"id": 6, "name": "Erebus Swordsmith", "email": "swordsmith@example.com", "age": 51},
]

# Convert data to a Pandas DataFrame (optional)
df = pd.DataFrame(data)


class DataTableState(rx.State):
    table_data: list[dict] = data
    selected_row: dict = {}

    def select_row(self, row: dict):
        """Update the selected row in the state."""
        self.selected_row = row

def custom_row(row: dict):
    """Render a clickable row."""
    return rx.hstack(
        rx.text(row["id"], width="10%"),
        rx.text(row["name"], width="20%"),
        rx.text(row["email"], width="35%"),
        rx.text(row["age"], width="12%"),
        rx.button(
            "Select", 
            on_click=lambda: DataTableState.select_row(row), 
            width="10vw", 
            color_scheme=rx.color_mode_cond(dark="grass", light="plum"),
            cursor="pointer"
        ),
        width="100%",
        padding_left="30px",
        cursor="pointer",
        align="center",
        _hover={
            "background_color": f"{rx.color_mode_cond(dark="rgba(0,255,0,0.1)", light="rgba(255, 0, 255, 0.1)")}",
            "border_radius": "12px"
            },
    )

def index():
    return rx.center(
        rx.vstack(
            rx.color_mode.button(position="top-right"),
            rx.heading("Client Data Table", font_size="1.5em"),
            # Custom table header
            rx.hstack(
                rx.text("ID", width="10%", font_weight="bold"),
                rx.text("Name", width="20%", font_weight="bold"),
                rx.text("Email", width="35%", font_weight="bold"),
                rx.text("Age", width="12%", font_weight="bold"),
                rx.text("Action", width="20%", font_weight="bold", padding_left="5%"),
                width="100%",
                background_color=rx.color_mode_cond(dark="rgba(255,255,255,0.2)", light="rgba(40,0,40,0.1)"),
                padding="10px 0 10px 30px",
                border_radius="12px",
            ),
            # Render rows with clickable buttons
            rx.foreach(
                DataTableState.table_data,
                custom_row
            ),
            # Display selected row details
            rx.cond(
                DataTableState.selected_row,
                rx.text(
                    f" 🥇 {DataTableState.selected_row.get('name', 'None')} "
                    f"({DataTableState.selected_row.get('email', '')})",
                    style={
                        "border": f"1px solid {rx.color_mode_cond(dark="green", light="purple")}",
                        "margin_top": "5vh",
                        "padding": "20px",
                        "border_radius": "12px",
                        "font_weight": "800",
                        "background": f"{rx.color_mode_cond(dark="#147e575f", light="#9e3f9e71")}"
                    }
                ),
            ),
            align="center",
            width="80%",
            border=f"1px solid {rx.color_mode_cond(dark="rgba(255,255,255,0.5)", light="rgba(0,0,0,0.2)")}",
            padding="6vh 1vw",
            box_shadow=f"0 10px 30px {rx.color_mode_cond(dark="rgba(255,255,255, 0.3)", light="rgba(0,0,0,0.3)")}",
            border_radius="5px"

        ),
        width="100%",
        height="100vh",
    )

app = rx.App()
app.add_page(index, title="Client Data Table")